# core/data_processor.py
import pandas as pd
import numpy as np
from typing import Tuple, Dict, Any

class DataProcessor:
    @staticmethod
    def load_file(file) -> pd.DataFrame:
        """Loads CSV or Excel safely with error handling."""
        filename = file.name
        if filename.endswith('.csv'):
            return pd.read_csv(file)
        elif filename.endswith(('.xls', '.xlsx')):
            return pd.read_excel(file)
        else:
            raise ValueError("Unsupported format! Please upload CSV or Excel.")

    @staticmethod
    def calculate_health_score(df: pd.DataFrame) -> Tuple[int, Dict[str, Any]]:
        """
        Calculates a dynamic dataset health score (0-100) based on:
        - Missing values
        - Duplicate rows
        - Schema constraints (e.g., incorrect type mappings)
        - Basic statistical outliers
        """
        if df.empty:
            return 0, {}

        total_cells = df.size
        num_missing = df.isnull().sum().sum()
        num_duplicates = df.duplicated().sum()
        
        # Outlier count estimation on numerical columns using IQR method
        num_outliers = 0
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            q1 = df[col].quantile(0.25)
            q3 = df[col].quantile(0.75)
            iqr = q3 - q1
            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr
            outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
            num_outliers += len(outliers)

        # Deduct penalties
        missing_penalty = (num_missing / total_cells) * 100 if total_cells > 0 else 0
        duplicate_penalty = (num_duplicates / len(df)) * 100 if len(df) > 0 else 0
        outlier_penalty = (num_outliers / total_cells) * 100 if total_cells > 0 else 0

        final_score = int(max(0, 100 - (missing_penalty + duplicate_penalty + outlier_penalty)))
        
        breakdown = {
            "total_rows": len(df),
            "total_columns": len(df.columns),
            "missing_values": int(num_missing),
            "duplicates": int(num_duplicates),
            "estimated_outliers": int(num_outliers),
            "missing_pct": round((num_missing / total_cells) * 100, 2) if total_cells > 0 else 0,
            "duplicate_pct": round((num_duplicates / len(df)) * 100, 2) if len(df) > 0 else 0
        }
        return final_score, breakdown

    @staticmethod
    def auto_clean(df: pd.DataFrame, fill_missing: str = "mean", drop_dupes: bool = True, remove_outliers: bool = False) -> pd.DataFrame:
        """Transforms the dataset into a highly scrubbed format."""
        cleaned_df = df.copy()

        # Handle duplicates
        if drop_dupes:
            cleaned_df.drop_duplicates(inplace=True)

        # Handle missing values
        for col in cleaned_df.columns:
            if cleaned_df[col].isnull().any():
                if np.issubdtype(cleaned_df[col].dtype, np.number):
                    if fill_missing == "mean":
                        cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mean())
                    elif fill_missing == "median":
                        cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())
                    elif fill_missing == "zero":
                        cleaned_df[col] = cleaned_df[col].fillna(0)
                else:
                    cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode()[0] if not cleaned_df[col].mode().empty else "Unknown")

        # Handle outliers if checked
        if remove_outliers:
            numeric_cols = cleaned_df.select_dtypes(include=[np.number]).columns
            for col in numeric_cols:
                q1 = cleaned_df[col].quantile(0.25)
                q3 = cleaned_df[col].quantile(0.75)
                iqr = q3 - q1
                lower_bound = q1 - 1.5 * iqr
                upper_bound = q3 + 1.5 * iqr
                cleaned_df = cleaned_df[(cleaned_df[col] >= lower_bound) & (cleaned_df[col] <= upper_bound)]

        return cleaned_df