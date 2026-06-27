import pandas as pd
import numpy as np
from typing import Tuple, Dict, Any


class DataProcessor:

    @staticmethod
    def load_file(file) -> pd.DataFrame:
        """Load CSV or Excel file"""

        filename = file.name.lower()

        if filename.endswith(".csv"):
            return pd.read_csv(file)

        elif filename.endswith((".xls", ".xlsx")):
            return pd.read_excel(file)

        raise ValueError("Unsupported file format")


    @staticmethod
    def calculate_health_score(df: pd.DataFrame) -> Tuple[int, Dict[str, Any]]:

        if df.empty:
            return 0, {}

        total_cells = df.size

        missing = int(df.isnull().sum().sum())

        duplicates = int(df.duplicated().sum())

        outliers = 0

        numeric_cols = df.select_dtypes(include="number").columns

        for col in numeric_cols:

            q1 = df[col].quantile(0.25)

            q3 = df[col].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - 1.5 * iqr

            upper = q3 + 1.5 * iqr

            outliers += len(df[(df[col] < lower) | (df[col] > upper)])

        score = max(
            0,
            int(
                100
                - (
                    (missing / total_cells) * 100
                    + (duplicates / len(df)) * 100
                    + (outliers / total_cells) * 100
                )
            ),
        )

        details = {
            "total_rows": len(df),
            "total_columns": len(df.columns),
            "missing_values": missing,
            "duplicates": duplicates,
            "estimated_outliers": outliers,
        }

        return score, details


    @staticmethod
    def auto_clean(
        df: pd.DataFrame,
        fill_missing: str = "mean",
        drop_dupes: bool = True,
        remove_outliers: bool = False,
    ) -> pd.DataFrame:

        cleaned_df = df.copy()

        # Remove duplicates
        if drop_dupes:
            cleaned_df = cleaned_df.drop_duplicates()

        # Fill missing values
        for col in cleaned_df.columns:

            if not cleaned_df[col].isnull().any():
                continue

            # Numeric columns
            if pd.api.types.is_numeric_dtype(cleaned_df[col]):

                if fill_missing == "mean":
                    cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mean())

                elif fill_missing == "median":
                    cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())

                elif fill_missing == "zero":
                    cleaned_df[col] = cleaned_df[col].fillna(0)

            # Text / Category / String columns
            else:

                mode = cleaned_df[col].mode()

                if len(mode):
                    cleaned_df[col] = cleaned_df[col].fillna(mode.iloc[0])

                else:
                    cleaned_df[col] = cleaned_df[col].fillna("Unknown")

        # Remove Outliers
        if remove_outliers:

            numeric_cols = cleaned_df.select_dtypes(include="number").columns

            for col in numeric_cols:

                q1 = cleaned_df[col].quantile(0.25)

                q3 = cleaned_df[col].quantile(0.75)

                iqr = q3 - q1

                lower = q1 - 1.5 * iqr

                upper = q3 + 1.5 * iqr

                cleaned_df = cleaned_df[
                    (cleaned_df[col] >= lower)
                    & (cleaned_df[col] <= upper)
                ]

        cleaned_df.reset_index(drop=True, inplace=True)

        return cleaned_df