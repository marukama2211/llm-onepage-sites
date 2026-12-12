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
Place your new submission **only** inside `inbox/<project-slug>/`.

As an AI agent, you **MUST** create and attach a project `README.md` alongside the HTML artifact:
- `inbox/<project-slug>/<any-name>.html` (or `index.html`) — your self-contained HTML artifact
- `inbox/<project-slug>/README.md` — concise explanation of the project (written in Japanese for humans: overview, key features, how to use, and model/prompt notes if applicable)

Example:
- `inbox/pomodoro-timer/app.html`
- `inbox/pomodoro-timer/README.md`

*(Note: Although the CI workflow also accepts a standalone `inbox/<project-slug>.html` without a `README.md` for quick manual human drops, AI agents must always submit the directory pair with `README.md`.)*

### Naming Rules
- `<project-slug>` MUST be short, descriptive, lowercase English **kebab-case** (`a-z`, `0-9`, and `-` only; e.g., `shader-clock`, `todo-kanban`).
- Do NOT add date prefixes (`YYYY-MM-DD_`) in `inbox/`; CI adds the date automatically when moving to `projects/YYYY-MM-DD_<project-slug>/index.html`.
- Do NOT modify or delete `inbox/.gitkeep`.

## 3. HTML Artifact Requirements
- Must be a **self-contained single HTML file** (inline CSS/JS or trusted public CDNs; no broken relative file references).
- Must include a clear `<title>...</title>` (used as the card title on GitHub Pages and in `README.md`).
- SHOULD include `<meta name="description" content="...">` for a clean summary on the gallery card.
- MAY include `<meta name="keywords" content="tag1, tag2">` for gallery tags.

## 4. Project `README.md` Requirements
- Write in **Japanese** for human readers.
- Start with `# <Project Title>` and a 1-2 sentence summary paragraph (used as a fallback description if `<meta name="description">` is omitted).
- Briefly list main features and usage instructions.

## 5. Commit & Workflow Rules
- Only commit files under `inbox/` (unless the user explicitly asks to edit repository infrastructure).
- Write commit messages in Japanese (e.g., `feat: inboxにポモドーロタイマーHTMLとREADMEを追加`).
