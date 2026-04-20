"""
Prediction Module
Make predictions using trained models
"""
import numpy as np
import joblib
from pathlib import Path
from config import MODELS_DIR


class CrowdPredictor:
    """Make predictions on bus crowd levels"""

    def __init__(self, model_path, scaler_path=None):
        """
        Initialize predictor with a trained model

        Args:
            model_path: Path to the trained model file
            scaler_path: Path to the feature scaler file
        """
        self.model = self._load_model(model_path)
        self.scaler = self._load_scaler(scaler_path) if scaler_path else None

    def _load_model(self, path):
        """Load the trained model"""
        model_file = MODELS_DIR / path if not Path(path).is_absolute() else Path(path)

        if not model_file.exists():
            raise FileNotFoundError(f"Model not found: {model_file}")

        return joblib.load(model_file)

    def _load_scaler(self, path):
        """Load the feature scaler"""
        scaler_file = MODELS_DIR / path if not Path(path).is_absolute() else Path(path)

        if not scaler_file.exists():
            raise FileNotFoundError(f"Scaler not found: {scaler_file}")

        return joblib.load(scaler_file)

    def predict(self, features):
        """
        Make a prediction

        Args:
            features: Array or list of features

        Returns:
            Predicted crowd level
        """
        # Convert to numpy array if needed
        if isinstance(features, list):
            features = np.array(features).reshape(1, -1)

        # Scale features if scaler is available
        if self.scaler:
            features = self.scaler.transform(features)

        # Make prediction
        prediction = self.model.predict(features)

        return prediction[0]

    def predict_batch(self, features_batch):
        """
        Make predictions for a batch of samples

        Args:
            features_batch: 2D array of feature samples

        Returns:
            Array of predictions
        """
        # Scale features if scaler is available
        if self.scaler:
            features_batch = self.scaler.transform(features_batch)

        # Make predictions
        predictions = self.model.predict(features_batch)

        return predictions

    def predict_with_confidence(self, features):
        """
        Make a prediction and estimate confidence
        (For tree-based models that provide std estimates)

        Args:
            features: Array or list of features

        Returns:
            Tuple of (prediction, confidence_score)
        """
        prediction = self.predict(features)
        confidence = 0.85  # Placeholder - depends on model type

        return prediction, confidence


if __name__ == "__main__":
    # Example usage
    # predictor = CrowdPredictor("random_forest.joblib", "scaler.joblib")
    # features = [8, 1, 25, "sunny", 22]  # hour, day_of_week, day_of_month, weather, temp
    # prediction = predictor.predict(features)
    # print(f"Predicted crowd level: {prediction}")
    pass
