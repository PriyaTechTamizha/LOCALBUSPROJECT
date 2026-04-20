"""
Model Training Module
Train and evaluate various ML models for crowd prediction
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
from pathlib import Path
from config import MODELS_DIR


class ModelTrainer:
    """Train and evaluate ML models for crowd prediction"""

    def __init__(self, test_size=0.2, random_state=42):
        self.test_size = test_size
        self.random_state = random_state
        self.models = {}
        self.scaler = StandardScaler()
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None

    def prepare_data(self, X, y, feature_names=None):
        """Prepare data for training"""
        # Split data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=self.test_size, random_state=self.random_state
        )

        # Scale features
        self.X_train = self.scaler.fit_transform(self.X_train)
        self.X_test = self.scaler.transform(self.X_test)

        print(f"Data prepared: {self.X_train.shape[0]} training, {self.X_test.shape[0]} test samples")

    def train_linear_regression(self):
        """Train linear regression model"""
        model = LinearRegression()
        model.fit(self.X_train, self.y_train)
        self.models["linear_regression"] = model

        self._evaluate_model("linear_regression", model)

    def train_random_forest(self, n_estimators=100, max_depth=10):
        """Train random forest model"""
        model = RandomForestRegressor(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=self.random_state,
            n_jobs=-1,
        )
        model.fit(self.X_train, self.y_train)
        self.models["random_forest"] = model

        self._evaluate_model("random_forest", model)

    def train_gradient_boosting(self, n_estimators=100, learning_rate=0.1):
        """Train gradient boosting model"""
        model = GradientBoostingRegressor(
            n_estimators=n_estimators,
            learning_rate=learning_rate,
            random_state=self.random_state,
        )
        model.fit(self.X_train, self.y_train)
        self.models["gradient_boosting"] = model

        self._evaluate_model("gradient_boosting", model)

    def _evaluate_model(self, model_name, model):
        """Evaluate model performance"""
        y_pred = model.predict(self.X_test)

        mae = mean_absolute_error(self.y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(self.y_test, y_pred))
        r2 = r2_score(self.y_test, y_pred)

        print(f"\n{model_name.upper()} Results:")
        print(f"  MAE:  {mae:.4f}")
        print(f"  RMSE: {rmse:.4f}")
        print(f"  R²:   {r2:.4f}")

        return {"mae": mae, "rmse": rmse, "r2": r2}

    def cross_validate(self, model_name, cv=5):
        """Perform cross-validation"""
        if model_name not in self.models:
            raise ValueError(f"Model '{model_name}' not trained yet.")

        scores = cross_val_score(
            self.models[model_name], self.X_train, self.y_train, cv=cv, scoring="r2"
        )

        print(f"\n{model_name} Cross-Validation:")
        print(f"  Scores: {scores}")
        print(f"  Mean: {scores.mean():.4f} (+/- {scores.std():.4f})")

        return scores

    def save_model(self, model_name, filename=None):
        """Save trained model to disk"""
        if model_name not in self.models:
            raise ValueError(f"Model '{model_name}' not found.")

        if filename is None:
            filename = f"{model_name}.joblib"

        path = MODELS_DIR / filename
        path.parent.mkdir(parents=True, exist_ok=True)

        joblib.dump(self.models[model_name], path)
        print(f"Model saved: {path}")

    def load_model(self, filename):
        """Load a trained model from disk"""
        path = MODELS_DIR / filename
        if not path.exists():
            raise FileNotFoundError(f"Model not found: {path}")

        model = joblib.load(path)
        return model

    def save_scaler(self, filename="scaler.joblib"):
        """Save the feature scaler"""
        path = MODELS_DIR / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.scaler, path)
        print(f"Scaler saved: {path}")

    def get_feature_importance(self, model_name):
        """Get feature importance for tree-based models"""
        if model_name not in self.models:
            raise ValueError(f"Model '{model_name}' not found.")

        model = self.models[model_name]
        if not hasattr(model, "feature_importances_"):
            raise ValueError(f"Model '{model_name}' does not support feature importance.")

        return model.feature_importances_


if __name__ == "__main__":
    # Example usage
    # trainer = ModelTrainer()
    # X = pd.read_csv("features.csv")
    # y = pd.read_csv("target.csv")
    # trainer.prepare_data(X, y)
    # trainer.train_linear_regression()
    # trainer.train_random_forest()
    # trainer.train_gradient_boosting()
    pass
