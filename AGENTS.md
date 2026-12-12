# AGENTS.md

Check `projects.json` first to decide whether this is an update or a new project:

- **If a matching project exists**: Edit `index.html` or `README.md` inside its existing `projects/<id>/` folder.
- **If it is new**: Create `projects/YYYY-MM-DD_<slug>/` (today's date, lowercase English kebab-case `<slug>`) and place:
  - `index.html`: Self-contained single HTML file with `<title>` (optional: `<meta name="description">`, `<meta name="keywords">`).
  - `README.md`: Brief Japanese explanation for humans (title, summary, usage).

Use a Japanese commit message (e.g., `feat: projectsにポモドーロタイマーを追加` / `fix: projectsのCHRONOSを更新`).
