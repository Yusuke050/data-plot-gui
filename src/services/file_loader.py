"""ファイル読み込みサービス"""
from pathlib import Path
import pandas as pd

from ..domain.dataset import DataSet
from ..domain.column_meta import ColumnMeta


class FileLoaderError(Exception):
    """ファイル読み込みエラー"""
    pass


class FileLoader:
    """CSV/Excelファイルを読み込むサービスクラス"""

    @staticmethod
    def load_file(
        file_path: str | Path,
        sheet_name: str | None = None
    ) -> DataSet:
        """ファイルを読み込んでDataSetを作成する

        Args:
            file_path: 読み込むファイルのパス
            sheet_name: Excelシート名（CSVの場合は不要）

        Returns:
            DataSet: 読み込んだデータセット

        Raises:
            FileLoaderError: ファイル読み込みに失敗した場合
        """
        path = Path(file_path)

        if not path.exists():
            raise FileLoaderError(f"ファイルが見つかりません: {path}")

        try:
            # ファイル拡張子に応じて読み込み
            suffix = path.suffix.lower()

            if suffix == ".csv":
                df = FileLoader._load_csv(path)
            elif suffix in [".xlsx", ".xls"]:
                df = FileLoader._load_excel(path, sheet_name)
            else:
                error_msg = f"サポートされていないファイル形式です: {suffix}"
                raise FileLoaderError(error_msg)

            # カラムメタデータを作成
            column_metas = [
                ColumnMeta(original_name=col, display_name=col, enabled=True)
                for col in df.columns
            ]

            # DataSetを作成
            dataset = DataSet(
                file_path=path,
                sheet_name=sheet_name,
                data=df,
                column_metas=column_metas
            )

            return dataset

        except FileLoaderError:
            raise
        except Exception as e:
            error_msg = f"ファイル読み込み中にエラーが発生しました: {str(e)}"
            raise FileLoaderError(error_msg)

    @staticmethod
    def _load_csv(path: Path) -> pd.DataFrame:
        """CSVファイルを読み込む

        Args:
            path: CSVファイルのパス

        Returns:
            pd.DataFrame: 読み込んだデータフレーム
        """
        try:
            # まずUTF-8で試す
            return pd.read_csv(path, encoding="utf-8")
        except UnicodeDecodeError:
            # UTF-8で失敗したらShift_JISで試す（日本語CSV対応）
            try:
                return pd.read_csv(path, encoding="shift_jis")
            except UnicodeDecodeError:
                # それでも失敗したらCP932で試す
                return pd.read_csv(path, encoding="cp932")

    @staticmethod
    def _load_excel(path: Path, sheet_name: str | None = None) -> pd.DataFrame:
        """Excelファイルを読み込む

        Args:
            path: Excelファイルのパス
            sheet_name: シート名（Noneの場合は最初のシート）

        Returns:
            pd.DataFrame: 読み込んだデータフレーム
        """
        if sheet_name is None:
            # シート名未指定時は最初のシートを読み込む
            return pd.read_excel(path, sheet_name=0)
        else:
            return pd.read_excel(path, sheet_name=sheet_name)

    @staticmethod
    def get_excel_sheet_names(file_path: str | Path) -> list[str]:
        """Excelファイルのシート名リストを取得する

        Args:
            file_path: Excelファイルのパス

        Returns:
            list[str]: シート名のリスト

        Raises:
            FileLoaderError: ファイル読み込みに失敗した場合
        """
        path = Path(file_path)

        if not path.exists():
            raise FileLoaderError(f"ファイルが見つかりません: {path}")

        try:
            excel_file = pd.ExcelFile(path)
            return excel_file.sheet_names
        except Exception as e:
            error_msg = f"Excelファイルの読み込みに失敗しました: {str(e)}"
            raise FileLoaderError(error_msg)
