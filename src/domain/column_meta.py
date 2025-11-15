"""カラムメタデータ"""
from dataclasses import dataclass


@dataclass
class ColumnMeta:
    """カラムのメタデータを保持するデータクラス

    Attributes:
        original_name: CSVファイル内の元のカラム名
        display_name: 表示用のラベル名（ユーザーが編集可能）
        enabled: このカラムを使用するかどうか
    """
    original_name: str
    display_name: str
    enabled: bool = True

    def __post_init__(self) -> None:
        """初期化後の処理：display_nameが空の場合はoriginal_nameを使用"""
        if not self.display_name:
            self.display_name = self.original_name
