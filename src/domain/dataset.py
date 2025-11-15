"""データセット"""
from dataclasses import dataclass, field
from typing import Any
from pathlib import Path

from .column_meta import ColumnMeta


@dataclass
class DataSet:
    """読み込んだデータセットを保持するデータクラス

    Attributes:
        file_path: 読み込んだファイルのパス
        sheet_name: Excelシート名（CSVの場合はNone）
        data: pandas DataFrameとして読み込んだデータ（Any型でpandasへの依存を回避）
        column_metas: カラムごとのメタデータリスト
    """
    file_path: Path | None = None
    sheet_name: str | None = None
    data: Any = None  # pandas DataFrame（型ヒントでpandasに依存しないようAnyを使用）
    column_metas: list[ColumnMeta] = field(default_factory=list)

    @property
    def file_name(self) -> str:
        """ファイル名を返す"""
        if self.file_path:
            return self.file_path.name
        return ""

    @property
    def has_data(self) -> bool:
        """データが読み込まれているかどうかを返す"""
        return self.data is not None

    def get_column_names(self) -> list[str]:
        """カラム名のリストを返す"""
        if not self.has_data:
            return []
        return list(self.data.columns)

    def get_display_name(self, original_name: str) -> str:
        """元のカラム名から表示名を取得する"""
        for meta in self.column_metas:
            if meta.original_name == original_name:
                return meta.display_name
        return original_name
