# htmls

> **Live Gallery:** [https://marukama2211.github.io/htmls/](https://marukama2211.github.io/htmls/)

LLM や自分で作成した**単一ファイル HTML アプリケーション・実験作・可視化ページ**を集約し、自動一覧化・公開するアーカイブ＆ポータルリポジトリです。

---

## 仕組み（自動化パイプライン）

人間や LLM がやることは **`projects/YYYY-MM-DD_<slug>/` に HTML と `README.md` を置くだけ** です。ファイル名の正規化と一覧データ（`projects.json`）の生成は GitHub Actions 上の Python スクリプト（`scripts/sync_projects.py`）が自動で処理します。

```mermaid
flowchart LR
    A["人間 / LLM<br/>projects/YYYY-MM-DD_slug/ へ push"] --> B["GitHub Actions<br/>scripts/sync_projects.py"]
    B --> C["index.html 正規化＆メタデータ抽出"]
    C --> D["projects.json 自動更新"]
    D --> E["GitHub Pages 公開<br/>marukama2211.github.io/htmls/"]
```

### 自動で行われること
1. **ファイル名正規化**: `projects/<dir>/` 内に `index.html` が無い場合、任意の `.html` を自動で `index.html` にリネームします。
2. **メタデータ抽出**: HTML 内の `<title>`・`<meta name="description">`・`<meta name="keywords">` を自動解析します。
3. **データ更新**: ルートの [`projects.json`](./projects.json) を自動更新し、[`index.html`](./index.html)（GitHub Pages トップページ）のギャラリーに反映します。

---

## 公開プロジェクト一覧

- **ギャラリー（GitHub Pages）**: [https://marukama2211.github.io/htmls/](https://marukama2211.github.io/htmls/)
- **一覧データ（JSON）**: [`projects.json`](./projects.json)

---

## 投稿方法（人間・LLM共通）

詳しいエージェント向け規則は [`AGENTS.md`](./AGENTS.md) を参照してください。

- `projects/YYYY-MM-DD_<英語ケバブケース>/` ディレクトリを作成し、その中に `index.html`（または任意の `.html`）と `README.md` を入れて `main` へ push（または PR）する。

---

## リポジトリ構成

```text
htmls/
├── projects/               # プロジェクト格納先（ここに直接追加）
│   └── YYYY-MM-DD_slug/
│       ├── index.html      # メインHTML（任意名も自動でindex.html化）
│       └── README.md       # 任意のプロジェクト説明
├── scripts/
│   └── sync_projects.py    # HTML正規化・メタデータ抽出・projects.json更新スクリプト
├── .github/workflows/      # 自動実行ワークフロー
├── projects.json           # 自動生成される公開プロジェクト一覧データ
├── index.html              # GitHub Pages トップページ（projects.jsonを読み込む静的ギャラリー）
├── README.md               # リポジトリ説明（静的）
└── AGENTS.md               # LLM向けルール定義
```
