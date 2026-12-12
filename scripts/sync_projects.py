#!/usr/bin/env python3
"""
projects/ 配下の HTML アーティファクトを正規化し、
ルート README.md とルート index.html のプロジェクト一覧を更新するスクリプト。
"""

from __future__ import annotations

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote

BASE_PAGES_URL = "https://marukama2211.github.io/htmls/"
BASE_REPO_URL = "https://github.com/marukama2211/htmls/tree/main/"

ROOT_DIR = Path(__file__).resolve().parent.parent
PROJECTS_DIR = ROOT_DIR / "projects"
README_PATH = ROOT_DIR / "README.md"
ROOT_INDEX_PATH = ROOT_DIR / "index.html"

README_START = "<!-- AGENT_PAGES_START -->"
README_END = "<!-- AGENT_PAGES_END -->"
DATA_START = "<!-- PROJECTS_DATA_START -->"
DATA_END = "<!-- PROJECTS_DATA_END -->"


class MetadataParser(HTMLParser):
    """HTML から title / meta description / keywords を抽出する軽量パーサー。"""

    def __init__(self) -> None:
        super().__init__()
        self.in_title = False
        self.title_parts: list[str] = []
        self.description = ""
        self.tags: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_lower = tag.lower()
        if tag_lower == "title":
            self.in_title = True
        elif tag_lower == "meta":
            attr_map = {k.lower(): (v or "") for k, v in attrs}
            name = attr_map.get("name", "").lower()
            content = attr_map.get("content", "").strip()
            if name == "description" and content and not self.description:
                self.description = content
            elif name in ("keywords", "x-tags") and content:
                for item in content.split(","):
                    cleaned = item.strip()
                    if cleaned and cleaned not in self.tags:
                        self.tags.append(cleaned)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)

    @property
    def title(self) -> str:
        return re.sub(r"\s+", " ", "".join(self.title_parts)).strip()


def normalize_projects() -> list[Path]:
    """projects/<dir>/ 内の HTML と README のファイル名を正規化する。"""
    if not PROJECTS_DIR.exists():
        return []

    normalized: list[Path] = []
    for project_dir in sorted(PROJECTS_DIR.iterdir(), key=lambda p: p.name.lower()):
        if not project_dir.is_dir() or project_dir.name.startswith("."):
            continue

        index_file = project_dir / "index.html"
        if not index_file.is_file():
            html_files = sorted(
                (p for p in project_dir.iterdir() if p.is_file() and p.suffix.lower() in (".html", ".htm")),
                key=lambda p: (p.name.lower() != "index.html", p.name.lower()),
            )
            if html_files:
                html_files[0].rename(index_file)
                normalized.append(index_file)

        readme_file = project_dir / "README.md"
        if not readme_file.is_file():
            for item in project_dir.iterdir():
                if item.is_file() and item.name.lower() == "readme.md":
                    item.rename(readme_file)
                    normalized.append(readme_file)
                    break

    return normalized


def extract_readme_summary(readme_path: Path) -> str:
    """プロジェクト用 README.md から最初の説明段落を抽出する。"""
    text = readme_path.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("<!--") or stripped.startswith("!["):
            continue
        cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", stripped)
        return cleaned[:160]
    return ""


def collect_projects() -> list[dict[str, object]]:
    """projects/*/index.html を走査し、メタデータ一覧を返す。"""
    if not PROJECTS_DIR.exists():
        return []

    projects: list[dict[str, object]] = []
    for project_dir in sorted(PROJECTS_DIR.iterdir(), key=lambda p: p.name, reverse=True):
        if not project_dir.is_dir():
            continue
        index_file = project_dir / "index.html"
        if not index_file.is_file():
            continue

        raw_html = index_file.read_text(encoding="utf-8", errors="replace")
        parser = MetadataParser()
        try:
            parser.feed(raw_html)
        except Exception:
            pass

        dir_name = project_dir.name
        date_match = re.match(r"^(\d{4}-\d{2}-\d{2})_(.+)$", dir_name)
        if date_match:
            date_str = date_match.group(1)
            slug = date_match.group(2)
        else:
            date_str = ""
            slug = dir_name

        readme_file = project_dir / "README.md"
        has_readme = readme_file.is_file()

        description = parser.description
        if not description and has_readme:
            description = extract_readme_summary(readme_file)

        rel_dir = f"projects/{dir_name}"
        encoded_dir = f"projects/{quote(dir_name)}"

        projects.append(
            {
                "id": dir_name,
                "slug": slug,
                "date": date_str,
                "title": parser.title or slug,
                "description": description or "単一HTMLアーティファクト",
                "tags": parser.tags,
                "pagesUrl": f"{BASE_PAGES_URL}{encoded_dir}/",
                "repoUrl": f"{BASE_REPO_URL}{encoded_dir}",
                "readmeUrl": f"{BASE_REPO_URL}{encoded_dir}/README.md" if has_readme else None,
                "relativePath": f"{rel_dir}/index.html",
            }
        )

    return projects


def replace_marker_block(content: str, start_marker: str, end_marker: str, replacement: str) -> str:
    """開始・終了マーカー間の内容を置換する。"""
    start_count = content.count(start_marker)
    end_count = content.count(end_marker)

    if start_count == 0 and end_count == 0:
        return content.rstrip() + "\n\n" + replacement + "\n"
    if start_count == 1 and end_count == 1:
        before, remainder = content.split(start_marker, 1)
        _, after = remainder.split(end_marker, 1)
        return before + replacement + after
    raise ValueError(f"マーカーが不正です: {start_marker} / {end_marker}")


def update_readme(projects: list[dict[str, object]]) -> None:
    """ルート README.md の公開プロジェクト一覧テーブルを更新する。"""
    if not README_PATH.exists():
        return

    lines = [
        README_START,
        "## 公開プロジェクト一覧",
        "",
    ]

    if not projects:
        lines.append("_まだ公開されているプロジェクトはありません。`projects/` に HTML を追加すると自動で一覧化されます。_")
    else:
        lines.extend(
            [
                "| 公開日 | タイトル | 概要 | リンク |",
                "| :--- | :--- | :--- | :--- |",
            ]
        )
        for p in projects:
            date_str = str(p["date"] or "-")
            title = str(p["title"]).replace("|", "\\|")
            desc = str(p["description"]).replace("|", "\\|")
            pages_url = str(p["pagesUrl"])
            repo_url = str(p["repoUrl"])
            link_parts = [f"[Pages]({pages_url})", f"[Code]({repo_url})"]
            if p["readmeUrl"]:
                link_parts.append(f"[README]({p['readmeUrl']})")
            links_cell = " / ".join(link_parts)
            lines.append(f"| {date_str} | **{title}** | {desc} | {links_cell} |")

    lines.append(README_END)
    section = "\n".join(lines)

    content = README_PATH.read_text(encoding="utf-8")
    updated = replace_marker_block(content, README_START, README_END, section)
    README_PATH.write_text(updated, encoding="utf-8")


def update_root_index(projects: list[dict[str, object]]) -> None:
    """ルート index.html 内の JSON プロジェクトデータを更新する。"""
    if not ROOT_INDEX_PATH.exists():
        return

    json_payload = json.dumps(projects, ensure_ascii=False, indent=2).replace("</", "<\\/")
    block = "\n".join(
        [
            DATA_START,
            '<script id="projects-data" type="application/json">',
            json_payload,
            "</script>",
            DATA_END,
        ]
    )

    content = ROOT_INDEX_PATH.read_text(encoding="utf-8")
    updated = replace_marker_block(content, DATA_START, DATA_END, block)
    ROOT_INDEX_PATH.write_text(updated, encoding="utf-8")


def main() -> None:
    normalized = normalize_projects()
    if normalized:
        for path in normalized:
            print(f"ファイル名を正規化しました: {path.relative_to(ROOT_DIR)}")
    projects = collect_projects()
    update_readme(projects)
    update_root_index(projects)
    print(f"同期完了: 合計 {len(projects)} 件のプロジェクトを反映しました。")


if __name__ == "__main__":
    main()
