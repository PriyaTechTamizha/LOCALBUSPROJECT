"""
Utility Module
Helper functions and utilities
"""
import logging
from pathlib import Path
import json


def setup_logging(log_file=None, level=logging.INFO):
    """Setup logging configuration"""
    if log_file:
        log_file = Path(log_file)
        log_file.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file) if log_file else logging.NullHandler(),
        ],
    )

    return logging.getLogger(__name__)


def save_config(config_dict, filepath):
    """Save configuration to JSON file"""
    with open(filepath, "w") as f:
        json.dump(config_dict, f, indent=4)


def load_config(filepath):
    """Load configuration from JSON file"""
    with open(filepath, "r") as f:
        return json.load(f)


def validate_features(features, expected_n_features):
    """Validate input features"""
    if len(features) != expected_n_features:
        raise ValueError(
            f"Expected {expected_n_features} features, got {len(features)}"
        )
    return True


def create_feature_dict(**kwargs):
    """Create a feature dictionary from keyword arguments"""
    return kwargs


logger = setup_logging()
