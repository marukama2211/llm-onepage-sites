# htmls

> **Live Gallery:** [https://marukama2211.github.io/htmls/](https://marukama2211.github.io/htmls/)

LLM や自分で作成した**単一ファイル HTML アプリケーション・実験作・可視化ページ**を集約し、自動整理・自動公開するアーカイブ＆ポータルリポジトリです。

---

## 仕組み（完全自動化パイプライン）

人間や LLM がやることは **`inbox/` に HTML を置くだけ** です。ディレクトリ作成からリンク集約まで、すべて GitHub Actions 上の Python スクリプト（`scripts/sync_projects.py`）が自動で処理します。

```mermaid
flowchart LR
    A["人間 / LLM<br/>inbox/ へ HTML を push"] --> B["GitHub Actions<br/>scripts/sync_projects.py"]
    B --> C["projects/YYYY-MM-DD_slug/<br/>index.html へ自動変換・配置"]
    C --> D["README.md & index.html<br/>GitHub Pages リンクを自動追記"]
    D --> E["GitHub Pages 公開<br/>marukama2211.github.io/htmls/"]
```

### 自動で行われること
1. **`inbox/` の回収**: `inbox/<slug>.html`（または `inbox/<slug>/任意の.html` と任意の `README.md`）を検知します。
2. **ディレクトリ生成と変換**: `projects/YYYY-MM-DD_<slug>/` を作成し、アーティファクトを `index.html` として配置します。
3. **メタデータ抽出**: HTML 内の `<title>`・`<meta name="description">`・`<meta name="keywords">` を自動解析します。
4. **ポータル更新**: ルートの [`index.html`](./index.html)（GitHub Pages トップページ）およびこの `README.md` の一覧を自動更新します。

---

## 投稿方法（人間・LLM共通）

詳しいエージェント向け規則は [`AGENTS.md`](./AGENTS.md) を参照してください。

- **単一 HTML のみの場合**:
  `inbox/<英語ケバブケース>.html` として配置して `main` へ push（または PR）する。
- **プロジェクト用の説明 `README.md` も添えたい場合**:
  `inbox/<英語ケバブケース>/` ディレクトリを作り、その中に任意の `.html` と `README.md` を入れて push する。

> **注意**: ルートの `README.md` や `index.html`、`projects/` 配下を直接編集する必要はありません。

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
├── inbox/                  # 投稿専用ディレクトリ（ここにHTMLを入れるだけ）
├── projects/               # 自動生成されるプロジェクト格納先
│   └── YYYY-MM-DD_slug/
│       ├── index.html      # 変換されたメインHTML
│       └── README.md       # 任意のプロジェクト説明（ある場合）
├── scripts/
│   └── sync_projects.py    # 自動整理・メタデータ抽出・リンク更新スクリプト
├── .github/workflows/      # 自動実行ワークフロー
├── index.html              # GitHub Pages トップページ（検索・フィルタ付きギャラリー）
├── README.md               # リポジトリ説明＆自動更新リンク一覧
└── AGENTS.md               # LLM向け厳格ルール定義
```
