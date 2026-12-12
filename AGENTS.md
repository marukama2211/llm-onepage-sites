# Repository Rules for AI Agents (`AGENTS.md`)

This repository is an automated archive for LLM-generated single-file HTML applications and prototypes.
All directory creation, file renaming, and index/README updates are handled **exclusively by GitHub Actions**.

## 1. Strict Boundaries (DO NOT TOUCH)
When submitting a new HTML artifact, **DO NOT** create, modify, or delete any of the following:
- `projects/` (never create project directories manually)
- `README.md` (root README is auto-updated by CI)
- `index.html` (root portal page is auto-updated by CI)
- `scripts/`
- `.github/`

## 2. Where & How to Submit (`inbox/` ONLY)
Place your new submission **only** inside `inbox/`:

- **Option A — Single HTML file (no project README):**
  - Path: `inbox/<project-slug>.html`
  - Example: `inbox/pomodoro-timer.html`
- **Option B — HTML file with a project README (or extra local assets):**
  - Path: `inbox/<project-slug>/<any-name>.html` and `inbox/<project-slug>/README.md`
  - Example: `inbox/markdown-notes/app.html` + `inbox/markdown-notes/README.md`

### Naming Rules
- `<project-slug>` MUST be short, descriptive, lowercase English **kebab-case** (`a-z`, `0-9`, and `-` only; e.g., `shader-clock`, `todo-kanban`).
- Do NOT add date prefixes (`YYYY-MM-DD_`) in `inbox/`; CI adds the date automatically when moving to `projects/YYYY-MM-DD_<project-slug>/index.html`.
- Do NOT modify or delete `inbox/.gitkeep`.

## 3. HTML Artifact Requirements
- Must be a **self-contained single HTML file** (inline CSS/JS or trusted public CDNs; no broken relative file references).
- Must include a clear `<title>...</title>` (used as the card title on GitHub Pages and in `README.md`).
- SHOULD include `<meta name="description" content="...">` for a clean summary on the gallery card.
- MAY include `<meta name="keywords" content="tag1, tag2">` for gallery tags.

## 4. Commit & Workflow Rules
- Only commit files under `inbox/` (unless the user explicitly asks to edit repository infrastructure).
- Write commit messages in Japanese (e.g., `feat: inboxにポモドーロタイマーHTMLを追加`).
