# CSV/Excel グラフ可視化デスクトップアプリ — Claude 用仕様書（claude.md）

このドキュメントは、Python + PySide6 を用いて  
「CSV/Excel の研究データを GUI で読み込み・グラフ描画・ラベル編集できるデスクトップアプリ」を実装するための仕様書である。

Claude はこの仕様を読み、設計提案・コード生成・改善提案を行うこと。

---

## 1. 目的

- CSV / Excel の研究データを GUI 上で簡単に読み込み・可視化したい。
- pandas / matplotlib を活用して論文品質のグラフを生成したい。
- カラム名（ヘッダー）を元に「表示用ラベル」を編集できるようにしたい。
- macOS で動作するネイティブデスクトップアプリとして構築する。
- 完全ローカル・オフラインで利用する。

---

## 2. 開発環境（uv を使用）

### 初期化

```
uv init
uv add pyside6 pandas matplotlib openpyxl
```

### 実行

```
uv run python main.py
```

### 将来のビルド

```
uv add pyinstaller
uv run pyinstaller --windowed main.py
```

- pip / poetry / conda / pipenv は使用しない。
- 依存は `pyproject.toml` と `uv.lock` のみに統一。

---

## 3. 採用技術と禁止事項

### 採用技術

- Python 3.x（想定: 3.11）
- PySide6（Qt for Python）
- pandas
- matplotlib

### 禁止事項（Claude は以下を提案してはいけない）

- HTTP サーバ（Flask / FastAPI 等）
- 外部 API 呼び出し
- Qt WebEngine / Electron / Tauri など WebView
- 余計な外部ライブラリ追加（plotly / seaborn 等）
- Qt Designer（.ui ファイル）
- conda / pipenv / poetry
- Web 的 UI アニメーションの追加

---

## 4. UI レイアウト仕様（メイン画面）

```
---------------------------------------------------------
| MenuBar                                               |
---------------------------------------------------------
| [左パネル]                           | [右：グラフエリア]   |
|    (1) ファイル情報                 |   matplotlib Canvas  |
|        - ファイル名表示             |                      |
|        - シート選択（Excelのみ）    |                      |
|                                      |                      |
|    (2) グラフ設定                   |                      |
|        - X軸カラム選択              |                      |
|        - Y軸カラム選択              |                      |
|        - グラフ種類選択             |                      |
|        - 「描画」ボタン              |                      |
|                                      |                      |
|    (3) ラベル編集                   |                      |
|        - 「ラベル編集…」ボタン       |                      |
---------------------------------------------------------
| StatusBar                                               |
---------------------------------------------------------
```

- 左右分割は `QSplitter`
- 左パネルは `QVBoxLayout`
- 右パネルに matplotlib FigureCanvas を埋め込む
- 下に QStatusBar

---

## 5. ラベル編集ダイアログ仕様

### UI 内容

- QTableWidget

  - original_name（編集不可）
  - display_name（編集可）
  - enabled（チェックボックス）

- 入力欄

  - グラフタイトル
  - X 軸ラベル
  - Y 軸ラベル

- OK / Cancel ボタン

### 内部構造（例）

```
original_name: str
display_name: str
enabled: bool
```

DataFrame のカラム名自体は変更しない。  
表示名は別に保持し、描画時に適用する。

---

## 6. 機能スコープ

### v1（最初に実装）

- CSV / Excel 読み込み
- pandas DataFrame 化
- カラム名を X/Y ComboBox に反映
- 折れ線グラフを描画
- エラーは QMessageBox か StatusBar で通知

### v1.5（v1 完成後）

- ラベル編集ダイアログ
- display_name を軸/凡例/タイトルに反映
- グラフ種類の追加（scatter, bar）

### v2

- グラフ保存（PNG / PDF）
- 設定保存/読み込み
- Excel シート選択
- 複数系列・サブプロット対応

---

## 7. アーキテクチャ（ライト版クリーン構成）

### レイヤー構造

- **domain/**  
  データ構造（DataSet, ColumnMeta, GraphConfig）  
  pandas / matplotlib / PySide6 に依存しない。

- **services/**  
  pandas を使った読み込み、matplotlib を使った描画。

- **ui/**  
  PySide6 の画面処理。  
  ボタン操作・コンボボックス操作を services に渡す。

- **app.py**  
  QApplication → MainWindow 起動。

### ディレクトリ例

```
src/
  app.py

  domain/
    dataset.py
    column_meta.py
    graph_config.py

  services/
    file_loader.py
    graph_plotter.py

  ui/
    main_window.py
    label_dialog.py
```

---

## 8. コーディング方針

- 型ヒントを必ず付ける
- UI へビジネスロジックを混在させない
- 長すぎる関数を避ける
- エラーは例外を握り潰さずメッセージで通知
- Qt Designer は使わずコードでレイアウト構築

---

## 9. Claude へのお願い

- 大きな構成変更は必ず提案 → 合意後に実装
- 新しい依存ライブラリを追加する場合は理由を説明する
- uv の利用ルール（init/add/run）を必ず守る

---

## 10. ゴール

- CSV/Excel を読み込んでカラムを選択し、
- ラベル編集でキレイに整えたグラフを描画し、
- 後に PNG/PDF 保存できる GUI アプリを完成させる。

以上の目的に従って Claude は支援を行うこと。
