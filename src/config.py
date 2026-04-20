"""
Configuration settings for the Bus Crowd Prediction System
"""
import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Model directories
MODELS_DIR = PROJECT_ROOT / "models"

# Notebooks directory
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"

# Create directories if they don't exist
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, MODELS_DIR, NOTEBOOKS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# ML Model Configuration
MODEL_CONFIG = {
    "train_test_split": 0.2,
    "validation_split": 0.1,
    "random_state": 42,
    "n_jobs": -1,
}

# Feature Configuration
FEATURES_CONFIG = {
    "time_features": ["hour", "day_of_week", "month", "day_of_month"],
    "route_features": ["route_id", "route_type"],
    "weather_features": ["temperature", "humidity", "wind_speed", "weather_condition"],
    "categorical_features": ["route_type", "weather_condition", "day_of_week"],
    "numerical_features": ["hour", "temperature", "humidity", "wind_speed"],
}

# Training Configuration
TRAINING_CONFIG = {
    "epochs": 50,
    "batch_size": 32,
    "learning_rate": 0.001,
    "early_stopping_patience": 5,
}

# API Configuration
API_CONFIG = {
    "host": "0.0.0.0",
    "port": 5000,
    "debug": True,
}

# Logging Configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "log_file": PROJECT_ROOT / "logs" / "app.log",
}
