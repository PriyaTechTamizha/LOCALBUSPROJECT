"""
Feature Engineering Module
Creates and transforms features for the prediction model
"""
import pandas as pd
import numpy as np
from datetime import datetime


class FeatureEngineer:
    """Create and engineer features from raw data"""

    def __init__(self):
        self.data = None
        self.engineered_features = []

    def set_data(self, data):
        """Set the data to work with"""
        self.data = data.copy()

    def create_temporal_features(self, datetime_column):
        """Extract temporal features from datetime column"""
        if self.data is None:
            raise ValueError("No data set. Call set_data() first.")

        self.data[datetime_column] = pd.to_datetime(self.data[datetime_column])

        # Extract temporal features
        self.data["hour"] = self.data[datetime_column].dt.hour
        self.data["day_of_week"] = self.data[datetime_column].dt.dayofweek  # 0=Monday, 6=Sunday
        self.data["day_of_month"] = self.data[datetime_column].dt.day
        self.data["month"] = self.data[datetime_column].dt.month
        self.data["quarter"] = self.data[datetime_column].dt.quarter
        self.data["is_weekend"] = self.data["day_of_week"].isin([5, 6]).astype(int)

        temporal_features = ["hour", "day_of_week", "day_of_month", "month", "quarter", "is_weekend"]
        self.engineered_features.extend(temporal_features)

        print(f"Temporal features created: {temporal_features}")

    def create_cyclic_features(self):
        """Create cyclic encoding for temporal features"""
        if "hour" not in self.data.columns:
            raise ValueError("Hour feature not found. Create temporal features first.")

        # Cyclic encoding for hour (24-hour cycle)
        self.data["hour_sin"] = np.sin(2 * np.pi * self.data["hour"] / 24)
        self.data["hour_cos"] = np.cos(2 * np.pi * self.data["hour"] / 24)

        # Cyclic encoding for day_of_week (7-day cycle)
        if "day_of_week" in self.data.columns:
            self.data["day_sin"] = np.sin(2 * np.pi * self.data["day_of_week"] / 7)
            self.data["day_cos"] = np.cos(2 * np.pi * self.data["day_of_week"] / 7)

        cyclic_features = ["hour_sin", "hour_cos", "day_sin", "day_cos"]
        self.engineered_features.extend(cyclic_features)

        print(f"Cyclic features created: {cyclic_features}")

    def create_lag_features(self, column, lags=[1, 7, 24]):
        """Create lag features for time series data"""
        if self.data is None or column not in self.data.columns:
            raise ValueError(f"Column '{column}' not found in data.")

        for lag in lags:
            self.data[f"{column}_lag_{lag}"] = self.data[column].shift(lag)

        lag_features = [f"{column}_lag_{lag}" for lag in lags]
        self.engineered_features.extend(lag_features)

        print(f"Lag features created for {column}: {lag_features}")

    def create_rolling_features(self, column, windows=[7, 14, 30]):
        """Create rolling window features"""
        if self.data is None or column not in self.data.columns:
            raise ValueError(f"Column '{column}' not found in data.")

        for window in windows:
            self.data[f"{column}_rolling_mean_{window}"] = (
                self.data[column].rolling(window=window).mean()
            )
            self.data[f"{column}_rolling_std_{window}"] = (
                self.data[column].rolling(window=window).std()
            )

        rolling_features = [
            f"{column}_rolling_mean_{w}" for w in windows
        ] + [f"{column}_rolling_std_{w}" for w in windows]
        self.engineered_features.extend(rolling_features)

        print(f"Rolling features created for {column}: {rolling_features}")

    def create_interaction_features(self, feature1, feature2):
        """Create interaction between two features"""
        if self.data is None or feature1 not in self.data.columns or feature2 not in self.data.columns:
            raise ValueError("One or both features not found in data.")

        interaction_name = f"{feature1}_x_{feature2}"
        self.data[interaction_name] = self.data[feature1] * self.data[feature2]

        self.engineered_features.append(interaction_name)

        print(f"Interaction feature created: {interaction_name}")

    def create_statistical_features(self, column, group_by):
        """Create statistical features based on grouping"""
        if self.data is None or column not in self.data.columns:
            raise ValueError(f"Column '{column}' not found in data.")

        grouped_mean = self.data.groupby(group_by)[column].transform("mean")
        grouped_std = self.data.groupby(group_by)[column].transform("std")

        mean_name = f"{column}_mean_by_{group_by}"
        std_name = f"{column}_std_by_{group_by}"

        self.data[mean_name] = grouped_mean
        self.data[std_name] = grouped_std

        self.engineered_features.extend([mean_name, std_name])

        print(f"Statistical features created: {mean_name}, {std_name}")

    def get_engineered_data(self):
        """Return the data with engineered features"""
        return self.data

    def get_feature_names(self):
        """Return list of engineered feature names"""
        return self.engineered_features


if __name__ == "__main__":
    # Example usage
    # fe = FeatureEngineer()
    # df = pd.read_csv("processed_data.csv")
    # fe.set_data(df)
    # fe.create_temporal_features("datetime")
    # fe.create_cyclic_features()
    # fe.create_lag_features("crowd_level")
    # engineered_df = fe.get_engineered_data()
    pass
