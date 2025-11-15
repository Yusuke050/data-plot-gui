"""アプリケーションエントリーポイント"""
import sys
from PySide6.QtWidgets import QApplication

from .ui.main_window import MainWindow


def main() -> int:
    """アプリケーションのメイン関数

    Returns:
        int: 終了コード
    """
    # QApplicationを作成
    app = QApplication(sys.argv)

    # アプリケーション情報を設定
    app.setApplicationName("CSV/Excel グラフ可視化ツール")
    app.setOrganizationName("PlotPy")

    # メインウィンドウを作成して表示
    window = MainWindow()
    window.show()

    # イベントループを開始
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
