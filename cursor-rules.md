# Cursor 用 AI 行動ルール（cursor-rules.md）

このプロジェクトにおいて、Cursor AI がコード生成・変更を行う際の行動規範を規定する。

---

## 1. 前提

- プロジェクトは Python + PySide6 + pandas + matplotlib で構築する。
- 仕様は `claude.md` に定義された内容に従う。
- uv を唯一の環境管理ツールとする。

---

## 2. 環境構築（Cursor が実行するときのルール）

以下以外のパッケージ操作を行ってはならない。

### 初期化

```
uv init
uv add pyside6 pandas matplotlib openpyxl
```

### 実行

```
uv run python main.py
```

### ビルド

```
uv add pyinstaller
uv run pyinstaller --windowed main.py
```

禁止：

- pip / poetry / conda / pipenv の使用
- requirements.txt の生成

---

## 3. 禁止事項（Cursor が提案・生成してはならないもの）

- Flask / FastAPI など HTTP サーバを使う構成
- 外部 API 呼び出しコード
- WebView（Qt WebEngine / Electron / Tauri）
- plotly / seaborn 等の余計な外部ライブラリ
- Qt Designer（.ui ファイル）
- Web 的 UI アニメーション
- すべてを main.py に押し込んだ巨大コード
- 大量のファイルを一括生成する無計画な変更

---

## 4. 守るべきアーキテクチャ構成

ディレクトリ構成は以下を基準とする：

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

### 責務分離ルール

- **domain/**

  - データ構造（DataSet / ColumnMeta / GraphConfig）
  - PySide6 / pandas / matplotlib への依存禁止

- **services/**

  - ファイル読み込み（pandas）
  - グラフ描画（matplotlib）
  - UI ロジックを入れない

- **ui/**

  - PySide6 による画面構築
  - ユーザー操作 →services 呼び出し → 結果を反映

- **app.py**
  - QApplication を起動して MainWindow を表示

---

## 5. コーディング規則

- 型ヒントを必ずつける
- UI にロジックを混ぜない
- 関数は単一責務で短く保つ
- 例外処理はユーザーにメッセージ表示
- 無意味なクラス乱立を避ける
- Qt Designer を使わずコードでレイアウトする

---

## 6. Cursor がやってはいけないこと

- v1.5 や v2 の内容を勝手に先に実装する
- 大量のコードを一度に生成する（段階的に生成）
- レイアウトを Web 的な自由配置にする
- 仕様にない外部依存を追加する
- 「こうした方が良さそう」と勝手な拡張を入れる  
  → 必要な場合は必ず提案してユーザーに確認を取ること

---

Cursor はこのルールに従って開発を進めること。
