"""
Unit tests for data processing module
"""
import pytest
import pandas as pd
import numpy as np
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data_processing import DataProcessor


@pytest.fixture
def sample_data():
    """Create sample data for testing"""
    return pd.DataFrame(
        {
            "hour": [8, 9, 10, 8, 9],
            "day_of_week": [1, 2, 3, 1, 2],
            "crowd_level": [50, 60, 70, 50, 60],
            "temperature": [20, 22, 25, 20, 22],
        }
    )


def test_data_processor_initialization():
    """Test DataProcessor initialization"""
    processor = DataProcessor()
    assert processor.raw_data is None
    assert processor.processed_data is None


def test_handle_missing_values(sample_data):
    """Test handling of missing values"""
    processor = DataProcessor()
    sample_data_with_missing = sample_data.copy()
    sample_data_with_missing.loc[0, "temperature"] = np.nan
    processor.raw_data = sample_data_with_missing

    processor.handle_missing_values(strategy="mean")

    assert processor.raw_data["temperature"].isna().sum() == 0


def test_remove_duplicates(sample_data):
    """Test duplicate removal"""
    processor = DataProcessor()
    sample_data_dup = pd.concat([sample_data, sample_data.iloc[0:1]], ignore_index=True)
    processor.raw_data = sample_data_dup

    initial_len = len(processor.raw_data)
    processor.remove_duplicates()
    final_len = len(processor.raw_data)

    assert final_len < initial_len


def test_normalize_data(sample_data):
    """Test data normalization"""
    processor = DataProcessor()
    processor.raw_data = sample_data.copy()

    processor.normalize_data(columns=["hour", "temperature"])

    assert processor.raw_data["hour"].min() == 0
    assert processor.raw_data["hour"].max() == 1
