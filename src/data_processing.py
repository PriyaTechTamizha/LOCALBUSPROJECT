"""
Data Processing Module
Handles data loading, cleaning, and preprocessing
"""
import pandas as pd
import numpy as np
from pathlib import Path
from config import RAW_DATA_DIR, PROCESSED_DATA_DIR


class DataProcessor:
    """Process and clean bus crowd data"""

    def __init__(self):
        self.raw_data = None
        self.processed_data = None

    def load_data(self, filename):
        """Load data from CSV file"""
        try:
            path = RAW_DATA_DIR / filename
            self.raw_data = pd.read_csv(path)
            print(f"Data loaded: {self.raw_data.shape[0]} rows, {self.raw_data.shape[1]} columns")
            return self.raw_data
        except FileNotFoundError:
            print(f"File not found: {path}")
            return None

    def handle_missing_values(self, strategy="mean"):
        """Handle missing values in the dataset"""
        if self.raw_data is None:
            raise ValueError("No data loaded. Call load_data() first.")

        if strategy == "mean":
            self.raw_data.fillna(self.raw_data.mean(numeric_only=True), inplace=True)
        elif strategy == "median":
            self.raw_data.fillna(self.raw_data.median(numeric_only=True), inplace=True)
        elif strategy == "drop":
            self.raw_data.dropna(inplace=True)

        print(f"Missing values handled using {strategy} strategy")

    def remove_duplicates(self):
        """Remove duplicate rows"""
        if self.raw_data is None:
            raise ValueError("No data loaded. Call load_data() first.")

        initial_rows = len(self.raw_data)
        self.raw_data.drop_duplicates(inplace=True)
        removed = initial_rows - len(self.raw_data)
        print(f"Removed {removed} duplicate rows")

    def handle_outliers(self, method="iqr", threshold=1.5):
        """Remove or handle outliers"""
        if self.raw_data is None:
            raise ValueError("No data loaded. Call load_data() first.")

        numeric_columns = self.raw_data.select_dtypes(include=[np.number]).columns

        if method == "iqr":
            for col in numeric_columns:
                Q1 = self.raw_data[col].quantile(0.25)
                Q3 = self.raw_data[col].quantile(0.75)
                IQR = Q3 - Q1
                lower = Q1 - threshold * IQR
                upper = Q3 + threshold * IQR
                self.raw_data = self.raw_data[(self.raw_data[col] >= lower) & (self.raw_data[col] <= upper)]

        print(f"Outliers handled using {method} method")

    def normalize_data(self, columns=None):
        """Normalize numerical data to 0-1 range"""
        if self.raw_data is None:
            raise ValueError("No data loaded. Call load_data() first.")

        if columns is None:
            columns = self.raw_data.select_dtypes(include=[np.number]).columns

        for col in columns:
            min_val = self.raw_data[col].min()
            max_val = self.raw_data[col].max()
            self.raw_data[col] = (self.raw_data[col] - min_val) / (max_val - min_val)

        print(f"Normalized {len(columns)} columns")

    def save_processed_data(self, filename):
        """Save processed data to CSV"""
        if self.raw_data is None:
            raise ValueError("No data to save. Process data first.")

        output_path = PROCESSED_DATA_DIR / filename
        output_path.parent.mkdir(parents=True, exist_ok=True)
        self.raw_data.to_csv(output_path, index=False)
        print(f"Processed data saved to {output_path}")

    def get_data_summary(self):
        """Print summary statistics of the data"""
        if self.raw_data is None:
            raise ValueError("No data loaded.")

        print("\n=== Data Summary ===")
        print(self.raw_data.info())
        print("\n=== Statistical Summary ===")
        print(self.raw_data.describe())


if __name__ == "__main__":
    processor = DataProcessor()
    # Example usage - uncomment when you have data
    # processor.load_data("bus_crowd_data.csv")
    # processor.handle_missing_values()
    # processor.remove_duplicates()
    # processor.handle_outliers()
    # processor.normalize_data()
    # processor.save_processed_data("processed_bus_crowd_data.csv")
    # processor.get_data_summary()
