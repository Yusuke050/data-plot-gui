"""メインウィンドウ"""
from pathlib import Path

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QComboBox, QSplitter,
    QGroupBox, QFileDialog, QMessageBox, QStatusBar
)
from PySide6.QtCore import Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure

from ..domain.dataset import DataSet
from ..services.file_loader import FileLoader, FileLoaderError


class MainWindow(QMainWindow):
    """メインウィンドウクラス"""

    def __init__(self) -> None:
        super().__init__()

        # データセットを保持
        self.dataset: DataSet = DataSet()

        # ウィンドウの設定
        self.setWindowTitle("CSV/Excel グラフ可視化ツール")
        self.setGeometry(100, 100, 1200, 800)

        # UI構築
        self._setup_ui()

        # ステータスバー
        self.statusBar().showMessage("ファイルを読み込んでください")

    def _setup_ui(self) -> None:
        """UIをセットアップ"""
        # 中央ウィジェット
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # メインレイアウト（水平）
        main_layout = QHBoxLayout(central_widget)

        # スプリッター（左右分割）
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # 左パネル
        left_panel = self._create_left_panel()
        splitter.addWidget(left_panel)

        # 右パネル（グラフエリア）
        right_panel = self._create_right_panel()
        splitter.addWidget(right_panel)

        # スプリッターの初期サイズ比率を設定
        splitter.setStretchFactor(0, 1)  # 左パネル
        splitter.setStretchFactor(1, 3)  # 右パネル（グラフエリアを広く）

        main_layout.addWidget(splitter)

    def _create_left_panel(self) -> QWidget:
        """左パネル（設定エリア）を作成"""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # (1) ファイル情報グループ
        file_group = self._create_file_info_group()
        layout.addWidget(file_group)

        # (2) グラフ設定グループ（v1では基本機能のみ）
        graph_group = self._create_graph_settings_group()
        layout.addWidget(graph_group)

        # (3) ラベル編集グループ（v1.5で実装予定）
        label_group = self._create_label_edit_group()
        layout.addWidget(label_group)

        # スペーサー（下に余白を作る）
        layout.addStretch()

        return panel

    def _create_file_info_group(self) -> QGroupBox:
        """ファイル情報グループを作成"""
        group = QGroupBox("ファイル情報")
        layout = QVBoxLayout()

        # ファイル選択ボタン
        self.btn_open_file = QPushButton("ファイルを開く")
        self.btn_open_file.clicked.connect(self._on_open_file)
        layout.addWidget(self.btn_open_file)

        # ファイル名表示ラベル
        self.label_file_name = QLabel("ファイル: 未選択")
        self.label_file_name.setWordWrap(True)
        layout.addWidget(self.label_file_name)

        # シート選択（Excelのみ）- v2で実装予定
        self.label_sheet = QLabel("シート: -")
        self.label_sheet.setWordWrap(True)
        layout.addWidget(self.label_sheet)

        group.setLayout(layout)
        return group

    def _create_graph_settings_group(self) -> QGroupBox:
        """グラフ設定グループを作成"""
        group = QGroupBox("グラフ設定")
        layout = QVBoxLayout()

        # X軸カラム選択
        layout.addWidget(QLabel("X軸:"))
        self.combo_x_column = QComboBox()
        layout.addWidget(self.combo_x_column)

        # Y軸カラム選択
        layout.addWidget(QLabel("Y軸:"))
        self.combo_y_column = QComboBox()
        layout.addWidget(self.combo_y_column)

        # グラフ種類選択（v1では折れ線グラフのみ）
        layout.addWidget(QLabel("グラフ種類:"))
        self.combo_graph_type = QComboBox()
        self.combo_graph_type.addItem("折れ線グラフ", "line")
        layout.addWidget(self.combo_graph_type)

        # 描画ボタン
        self.btn_plot = QPushButton("描画")
        self.btn_plot.clicked.connect(self._on_plot)
        self.btn_plot.setEnabled(False)  # 最初は無効
        layout.addWidget(self.btn_plot)

        group.setLayout(layout)
        return group

    def _create_label_edit_group(self) -> QGroupBox:
        """ラベル編集グループを作成（v1.5で実装予定）"""
        group = QGroupBox("ラベル編集")
        layout = QVBoxLayout()

        # ラベル編集ボタン（v1.5で機能追加予定）
        self.btn_edit_labels = QPushButton("ラベル編集...")
        self.btn_edit_labels.setEnabled(False)
        layout.addWidget(self.btn_edit_labels)

        group.setLayout(layout)
        return group

    def _create_right_panel(self) -> QWidget:
        """右パネル（グラフエリア）を作成"""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # Matplotlibのキャンバスを作成
        self.figure = Figure(figsize=(8, 6))
        self.canvas = FigureCanvasQTAgg(self.figure)
        layout.addWidget(self.canvas)

        # 初期メッセージを表示
        ax = self.figure.add_subplot(111)
        ax.text(0.5, 0.5, "ファイルを読み込んでグラフを描画してください",
                ha='center', va='center', fontsize=12)
        ax.set_xticks([])
        ax.set_yticks([])
        self.canvas.draw()

        return panel

    def _on_open_file(self) -> None:
        """ファイルを開くボタンのハンドラ"""
        # ファイルダイアログを表示
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "ファイルを開く",
            "",
            "データファイル (*.csv *.xlsx *.xls);;CSV (*.csv);;Excel (*.xlsx *.xls);;すべてのファイル (*)"
        )

        if not file_path:
            return

        # ファイルを読み込む
        try:
            self.dataset = FileLoader.load_file(file_path)
            self._update_ui_after_load()
            self.statusBar().showMessage(
                f"ファイルを読み込みました: {self.dataset.file_name}")
            QMessageBox.information(
                self,
                "読み込み完了",
                f"ファイルを読み込みました\n\n"
                f"ファイル: {self.dataset.file_name}\n"
                f"行数: {len(self.dataset.data)}\n"
                f"列数: {len(self.dataset.get_column_names())}"
            )
        except FileLoaderError as e:
            self.statusBar().showMessage("ファイル読み込みエラー")
            QMessageBox.critical(self, "エラー", str(e))
        except Exception as e:
            self.statusBar().showMessage("予期しないエラーが発生しました")
            QMessageBox.critical(self, "エラー", f"予期しないエラーが発生しました:\n{str(e)}")

    def _update_ui_after_load(self) -> None:
        """ファイル読み込み後のUI更新"""
        # ファイル名表示を更新
        self.label_file_name.setText(f"ファイル: {self.dataset.file_name}")

        # カラム名をコンボボックスに設定
        column_names = self.dataset.get_column_names()

        self.combo_x_column.clear()
        self.combo_x_column.addItems(column_names)

        self.combo_y_column.clear()
        self.combo_y_column.addItems(column_names)

        # Y軸のデフォルトを2番目のカラムに設定（存在する場合）
        if len(column_names) > 1:
            self.combo_y_column.setCurrentIndex(1)

        # 描画ボタンを有効化
        self.btn_plot.setEnabled(True)

    def _on_plot(self) -> None:
        """描画ボタンのハンドラ"""
        if not self.dataset.has_data:
            QMessageBox.warning(self, "警告", "データが読み込まれていません")
            return

        # 選択されたカラムを取得
        x_column = self.combo_x_column.currentText()
        y_column = self.combo_y_column.currentText()

        if not x_column or not y_column:
            QMessageBox.warning(self, "警告", "X軸とY軸のカラムを選択してください")
            return

        try:
            # グラフを描画
            self._plot_graph(x_column, y_column)
            self.statusBar().showMessage("グラフを描画しました")
        except Exception as e:
            self.statusBar().showMessage("グラフ描画エラー")
            QMessageBox.critical(self, "エラー", f"グラフ描画中にエラーが発生しました:\n{str(e)}")

    def _plot_graph(self, x_column: str, y_column: str) -> None:
        """グラフを描画する

        Args:
            x_column: X軸に使用するカラム名
            y_column: Y軸に使用するカラム名
        """
        # 既存のグラフをクリア
        self.figure.clear()

        # 新しいグラフを作成
        ax = self.figure.add_subplot(111)

        # データを取得
        x_data = self.dataset.data[x_column]
        y_data = self.dataset.data[y_column]

        # 折れ線グラフを描画
        ax.plot(x_data, y_data, marker='o',
                linestyle='-', linewidth=2, markersize=6)

        # ラベルを設定（v1ではカラム名をそのまま使用）
        ax.set_xlabel(x_column, fontsize=12)
        ax.set_ylabel(y_column, fontsize=12)
        ax.set_title(f"{y_column} vs {x_column}", fontsize=14)

        # グリッド表示
        ax.grid(True, alpha=0.3)

        # レイアウト調整
        self.figure.tight_layout()

        # 描画
        self.canvas.draw()
