"""グラフ設定"""
from dataclasses import dataclass
from enum import Enum


class GraphType(Enum):
    """グラフの種類"""
    LINE = "line"      # 折れ線グラフ
    SCATTER = "scatter"  # 散布図
    BAR = "bar"       # 棒グラフ


@dataclass
class GraphConfig:
    """グラフ描画の設定を保持するデータクラス

    Attributes:
        x_column: X軸に使用するカラム名
        y_column: Y軸に使用するカラム名
        graph_type: グラフの種類
        title: グラフタイトル
        x_label: X軸ラベル
        y_label: Y軸ラベル
    """
    x_column: str = ""
    y_column: str = ""
    graph_type: GraphType = GraphType.LINE
    title: str = ""
    x_label: str = ""
    y_label: str = ""
