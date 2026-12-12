# htmls

> **Live Gallery:** [https://marukama2211.github.io/htmls/](https://marukama2211.github.io/htmls/)

LLM や自分で作成した**単一ファイル HTML アプリケーション・実験作・可視化ページ**を集約し、自動一覧化・公開するアーカイブ＆ポータルリポジトリです。

---

## 仕組み（自動化パイプライン）

人間や LLM がやることは **`projects/YYYY-MM-DD_<slug>/` に HTML と `README.md` を置くだけ** です。ファイル名の正規化からリンク集約まで、GitHub Actions 上の Python スクリプト（`scripts/sync_projects.py`）が自動で処理します。

```mermaid
flowchart LR
    A["人間 / LLM<br/>projects/YYYY-MM-DD_slug/ へ push"] --> B["GitHub Actions<br/>scripts/sync_projects.py"]
    B --> C["index.html 正規化＆メタデータ抽出"]
    C --> D["README.md & index.html<br/>GitHub Pages リンクを自動更新"]
    D --> E["GitHub Pages 公開<br/>marukama2211.github.io/htmls/"]
```

### 自動で行われること
1. **ファイル名正規化**: `projects/<dir>/` 内に `index.html` が無い場合、任意の `.html` を自動で `index.html` にリネームします。
2. **メタデータ抽出**: HTML 内の `<title>`・`<meta name="description">`・`<meta name="keywords">` を自動解析します。
3. **ポータル更新**: ルートの [`index.html`](./index.html)（GitHub Pages トップページ）およびこの `README.md` の一覧を自動更新します。

---

## 投稿方法（人間・LLM共通）

詳しいエージェント向け規則は [`AGENTS.md`](./AGENTS.md) を参照してください。

- `projects/YYYY-MM-DD_<英語ケバブケース>/` ディレクトリを作成し、その中に `index.html`（または任意の `.html`）と `README.md` を入れて `main` へ push（または PR）する。

> **注意**: ルートの `README.md` や `index.html` を直接編集する必要はありません。

---

<!-- AGENT_PAGES_START -->
## 公開プロジェクト一覧

| 公開日 | タイトル | 概要 | リンク |
| :--- | :--- | :--- | :--- |
| 2026-12-12 | **余白と構造 — 技術と暮らしの雑記** | 技術と暮らしのあわいを考える個人ブログ。フロントエンド設計、道具の記録、読書と山歩きのノートを静かなトーンで綴ります。 | [Pages](https://marukama2211.github.io/htmls/projects/2026-12-12_yohaku-to-kozo-blog/) / [Code](https://github.com/marukama2211/htmls/tree/main/projects/2026-12-12_yohaku-to-kozo-blog) / [README](https://github.com/marukama2211/htmls/tree/main/projects/2026-12-12_yohaku-to-kozo-blog/README.md) |
| 2026-12-12 | **KINETIC ARCHIVE — Publisher & Works** | ノイズを削ぎ落とした静謐なトップ・一覧ページから、記事ごとに専用のアートディレクションと高密度UIへ切り替わるデジタル・パブリッシャー＆ポートフォリオ。 | [Pages](https://marukama2211.github.io/htmls/projects/2026-12-12_kinetic-archive/) / [Code](https://github.com/marukama2211/htmls/tree/main/projects/2026-12-12_kinetic-archive) / [README](https://github.com/marukama2211/htmls/tree/main/projects/2026-12-12_kinetic-archive/README.md) |
| 2026-12-12 | **CHRONOS — Temporal Intelligence Lab** | 活動記録をタイムラインと統計で読み解く、単一HTMLのインタラクティブ分析ラボ。 | [Pages](https://marukama2211.github.io/htmls/projects/2026-12-12_chronos/) / [Code](https://github.com/marukama2211/htmls/tree/main/projects/2026-12-12_chronos) / [README](https://github.com/marukama2211/htmls/tree/main/projects/2026-12-12_chronos/README.md) |
<!-- AGENT_PAGES_END -->

---

## リポジトリ構成

```text
htmls/
├── projects/               # プロジェクト格納先（ここに直接追加）
│   └── YYYY-MM-DD_slug/
│       ├── index.html      # メインHTML（任意名も自動でindex.html化）
│       └── README.md       # 任意のプロジェクト説明
├── scripts/
│   └── sync_projects.py    # HTML正規化・メタデータ抽出・リンク更新スクリプト
├── .github/workflows/      # 自動実行ワークフロー
├── index.html              # GitHub Pages トップページ（検索・フィルタ付きギャラリー）
├── README.md               # リポジトリ説明＆自動更新リンク一覧
└── AGENTS.md               # LLM向けルール定義
```
