# WORLDFORGE — 3D World Editor

Three.js（CDN・バージョン固定 r128）によるブラウザ完結型の3Dシーンエディタです。プリミティブ配置・TransformControlsによる移動/回転/スケール・PBRマテリアル編集・4種類のライトとシャドウ・シーンJSON入出力・IndexedDB自動保存・Undo/Redoを単一HTMLに収めています。左にオブジェクト一覧、中央にビューポート、右にインスペクター、上部にツールバー、下部にステータスバーのダークテーマUIで、起動直後に床＋立方体＋球＋ライトの初期シーンを表示します。

## 主な機能

- **プリミティブ追加**（5種）: Box / Sphere / Cylinder / Cone / Plane。ジオメトリはタイプ別にキャッシュし共有
- **ライト追加**（4種）: Directional / Point / Spot / Ambient。オクタヘドロンのハンドルで選択・移動でき、Directionalは照射方向の矢印を表示
- **トランスフォーム**: TransformControls（W移動 / E回転 / Rスケール / Q選択のみ）＋インスペクターの数値入力。ドラッグ中はOrbitControlsを無効化してカメラが動かないことを保証
- **選択**: ビューポートのレイキャスト（ドラッグと区別する移動量しきい値付き）、またはアウトライナーから。選択は黄色のBoxHelperで明示
- **マテリアル編集**: 色 / Roughness / Metalness / 透明度（0.05〜1）/ ワイヤーフレーム / 発光色 / 発光強度（MeshStandardMaterial）
- **ライト編集**: 色 / 強度 / シャドウ有効化、Spotは角度・Penumbra・到達距離、Pointは到達距離
- **シーン設定**: 背景色 / グリッド / 座標軸 / シャドウ全体切替（PCFSoftShadowMap、ShadowMap解像度は1024）
- **シーン管理**: JSONエクスポート / インポート、新規プロジェクト、初期シーンへのリセット（いずれも確認モーダル付き）、Undo/Redo（60ステップ・連続同一スナップショット圧縮）
- **自動保存**: すべての変更を800msデバウンスでIndexedDBに書き込み、次回起動時に復元。失敗時はトーストで通知

## 使い方

1. `index.html` をブラウザで開きます（Three.js r128 / OrbitControls / TransformControls を unpkg の pinned バージョンから読み込み。オフライン時はエラー表示）。
2. 「追加」メニューからプリミティブまたはライトを配置。ドラッグで移動、`Shift+D` 複製、`Delete` 削除。
3. 右インスペクターで数値・色・スライダーを編集（反映はリアルタイム）。未選択時はシーン設定とカメラ操作を表示。
4. `F` で選択オブジェクトへフォーカス、`Ctrl+Z` / `Ctrl+Y` で Undo / Redo。
5. 「JSON保存」でシーンをダウンロード、「JSON読込」で復元。作業は自動保存されます。

## 技術構成

HTML、CSS、バニラ JavaScript（ES2022）、WebGL（Three.js r128・CDN pinned）。ビルド工程なしの単一ファイルです。シーンデータのサニタイズ・デフォルトシーン・Undo履歴・統計はDOMに依存しない `<script id="wf-core">` に分離されており、Node.jsでの単体テストが可能です。

### 設計上の要点

- **データ駆動アーキテクチャ**: シーンは `{version, objects[]}` のdescriptor配列が唯一の真実（source of truth）。Three.jsのノードはdescriptorから構築され、UI編集はdescriptor→ノードへの一方向反映。追加・削除・複製時に必ず同期する
- **不正JSONへの防御**: インポート時は `sanitizeScene` が型検証・数値クランプ・色の正規化・重複ID再採番・名前ユニーク化を行い、構文エラー・不正構造はトーストで通知して既存シーンを保護。`null`/`Infinity`/文字列などの敵対的値もすべて有効域に丸める
- **Undo/Redo**: 変更前のスナップショット（JSON文字列）を履歴に積む方式。ギズモのドラッグ終了・プロパティ変更（450msで連結）・追加/削除/複製・インポートでpush
- **パフォーマンス**: ジオメトリはタイプ別キャッシュで共有（削除時は破棄しない）、pixelRatioは2で頭打ち、オブジェクト上限500、インスペクター再描画はrAFで1フレームに集約、不要ノードはdispose
- **UI/コア分離**: コアは `window.WfCore` としてUI層から独立。UI層は描画・入力・永続化のみを担当
- **狭い画面**: 1080px/860px以下でパネル幅を段階縮小。`prefers-reduced-motion` 対応、`:focus-visible` でキーボード操作を支援

## 検証結果

- `node --check`: コア／UIスクリプトの構文検査 合格
- コア単体テスト **47項目 合格**（clamp/num/vec3/colorの正規化、全タイプのデフォルトdescriptor、sanitizeObjectのクランプ（スケール絶対値・不透明度・発光強度）、sanitizeSceneの往復同一性・不正入力3種のthrow・重複ID再採番・名前ユニーク化・500件上限・敵対的値の無害化、ensureUniqueNames、computeStats、Undo履歴のundo/redo・連続圧縮・上限・clear、JSONエクスポート/インポート往復、破損JSON検出、500オブジェクトのサニタイズ1秒以内）
- マークアップのID参照整合（UIが参照する全32IDの存在）・タグ整合（script 5組、html/body）合格
- 実装中に発見・修正: `color(null)` が `Number(null)=0` により黒 `#000000` に化けるバグ（null/undefined/空文字列はデフォルト色へフォールバックするよう修正）、負のスケールが絶対値化の前に下限クランプされて潰れるバグ（絶対値→クランプの順に修正）。いずれも単体テストで検出
