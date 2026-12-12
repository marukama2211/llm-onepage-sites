# AGENTS.md

GitHub Actions handles all project organization, `projects/` placement, and `README.md` / `index.html` updates automatically.

## Submission Rule

1. **Put files ONLY in `inbox/<slug>/`** (`<slug>`: lowercase kebab-case, no date prefix, e.g., `inbox/pomodoro-timer/`):
   - `index.html`: Self-contained single HTML file with `<title>` (optional: `<meta name="description">`, `<meta name="keywords">`).
   - `README.md`: Brief Japanese explanation for humans (title, 1–2 sentence overview, usage).
2. **Commit both files together in one commit** with a Japanese commit message (e.g., `feat: inboxにポモドーロタイマーを追加`). Never split HTML and `README.md` into separate commits.
3. **Do NOT touch** `projects/`, `README.md`, `index.html`, `scripts/`, `.github/`, or `inbox/.gitkeep`.
