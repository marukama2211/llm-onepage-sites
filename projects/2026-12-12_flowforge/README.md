# FLOWFORGE — Visual Node Programming

単一HTMLで完結するビジュアルプログラミング環境です。ノードをキャンバスに配置し、ポート同士を接続してデータフローグラフを組み立て、その場で実行できます。Unreal Engine Blueprint や ComfyUI のようなノードエディタの操作性を、ビルド工程なしのバニラJSで実装しました。

## 主な機能

- **ノード29種**（要求の26種＋Console/Text/Table/Chart 出力系を含む）
  - 入力: Number / String / Boolean / Array / Object
  - 演算: Add / Subtract / Multiply / Divide / Modulo / Power / Compare / Clamp / Random
  - 論理: AND / OR / NOT / If / Switch
  - データ処理: Map / Filter / Reduce / Sort / Merge / Split
  - 出力: Console / Text / Table / Chart（折れ線・棒・散布図）
- **エディタ操作**: ノード追加・移動・接続・接続解除・削除・複製・複数選択・グループ化・ズーム・パン・自動整列
- **実行エンジン**: トポロジカル順序で実行、循環参照の検出、ポート型チェック、ノード単位のエラー表示と実行結果（値＋プレビュー）、実行停止
- **式エンジン**: Map/Filter/Reduce 等の式は `eval` を使わない自前の再帰下降パーサーで解釈（変数・プロパティ/インデックスアクセス・三項演算子・論理演算・数値関数に対応）
- **データ管理**: ワークスペースのJSONインポート／エクスポート、Undo/Redo、localStorage自動保存、サンプルプロジェクト3種
- **UI**: 左にノードライブラリ、中央にSVGワイヤのキャンバス、右にプロパティインスペクタ、下部に実行ログ

## 使い方

1. `index.html` をブラウザで開きます。
2. 左ライブラリからノードをドラッグ、またはキャンバスダブルクリック／`Tab` で追加メニューを開きます。
3. 出力ポートから入力ポートへドラッグで接続。ポートをクリック、または `Alt`+クリックで接続解除できます。
4. `RUN`（`Ctrl+Enter`）で実行。ノード右上に実行値が表示され、Table/Chart ノードはプレビューを描画します。
5. `Ctrl+Z` / `Ctrl+Shift+Z` で Undo/Redo、`F` で画面フィット、`A` で自動整列、`G` で選択ノードをグループ化、`Delete` で削除します。

## 式エンジンの仕様

- 利用できる変数はノード種ごとに固定: Map / Filter は `a`（要素）と `i`（インデックス）、Reduce は `acc` / `a` / `i`、Sort のキー式は `a`。
- 演算子: `+ - * / % ^`、比較 `== != < <= > >=`、論理 `&& || !`、三項 `? :`、プロパティ `a.name`、インデックス `a[0]`。
- 関数: `abs sqrt floor ceil round min max pow len str num`。
- 構文解釈はホワイトリスト方式のAST評価のみで、任意コードの実行経路は存在しません。

## 技術構成

外部ライブラリ・ビルド工程なし。HTML、CSS、バニラJavaScript（ES2022）、SVG のみで構成した単一ファイルです。実行エンジンは DOM に依存しない `<script id="flow-core">` に分離されており、Node.js での単体テストが可能です。

## 検証結果

- `node --check` によるコア／モジュール両スクリプトの構文検査: 合格
- 実行エンジンのNode.js単体テスト 22項目（式パーサー、型チェック、循環検出、0除算、Map/Filter/Reduce、Switch動的出力、JSONサニタイズ、10,000要素パイプラインが500ms以内）: 全合格
- HTMLタグ整合性: 合格
