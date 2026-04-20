"""
Main application entry point
Flask API for serving crowd predictions with database integration
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
from src.prediction import CrowdPredictor
from src.database import DatabaseConnection
from src.config import API_CONFIG, MODELS_DIR
import logging
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize predictor (load when available)
try:
    predictor = CrowdPredictor("random_forest.joblib", "scaler.joblib")
    logger.info("Model loaded successfully")
    MODEL_LOADED = True
except Exception as e:
    logger.warning(f"Model not loaded: {e}")
    MODEL_LOADED = False

# Initialize database connection
try:
    db = DatabaseConnection(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "bus_crowd_prediction")
    )
    db.connect()
    DB_CONNECTED = True
    logger.info("Database connected successfully")
except Exception as e:
    logger.warning(f"Database connection failed: {e}")
    DB_CONNECTED = False
    db = None


@app.route("/", methods=["GET"])
def home():
    """Health check endpoint"""
    return jsonify(
        {
            "status": "running",
            "service": "Local Bus Crowd Prediction System",
            "version": "0.1.0",
        }
    )


@app.route("/api/predict", methods=["POST"])
def predict():
    """
    Make a crowd level prediction

    Expected JSON format:
    {
        "hour": int,
        "day_of_week": int,
        "day_of_month": int,
        "weather_condition": str,
        "temperature": float,
        ...other features
    }
    """
    if not MODEL_LOADED:
        return jsonify({"error": "Model not loaded"}), 503

    try:
        data = request.get_json()

        # Validate input
        if not data:
            return jsonify({"error": "No data provided"}), 400

        # Extract features in the correct order
        # Note: Adjust the order based on your model's training features
        features = [
            data.get("hour", 0),
            data.get("day_of_week", 0),
            data.get("day_of_month", 0),
            data.get("temperature", 20),
            # Add more features as needed
        ]

        # Make prediction
        prediction = predictor.predict(features)

        return jsonify(
            {
                "prediction": float(prediction),
                "input_features": data,
                "status": "success",
            }
        )

    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/batch-predict", methods=["POST"])
def batch_predict():
    """
    Make batch predictions

    Expected JSON format:
    {
        "samples": [
            [feature1, feature2, ...],
            [feature1, feature2, ...],
            ...
        ]
    }
    """
    if not MODEL_LOADED:
        return jsonify({"error": "Model not loaded"}), 503

    try:
        data = request.get_json()

        if "samples" not in data:
            return jsonify({"error": "No samples provided"}), 400

        samples = data["samples"]

        # Make batch predictions
        predictions = predictor.predict_batch(samples)

        return jsonify(
            {
                "predictions": [float(p) for p in predictions],
                "count": len(predictions),
                "status": "success",
            }
        )

    except Exception as e:
        logger.error(f"Batch prediction error: {str(e)}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/health", methods=["GET"])
def health():
    """Health check with model status"""
    return jsonify(
        {
            "status": "healthy" if MODEL_LOADED else "degraded",
            "model_loaded": MODEL_LOADED,
            "database_connected": DB_CONNECTED,
            "timestamp": str(datetime.now()),
        }
    )


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({"error": "Internal server error"}), 500


@app.route("/api/routes", methods=["GET"])
def get_routes():
    """Get all available bus routes"""
    if not DB_CONNECTED:
        return jsonify({"error": "Database not connected"}), 503

    try:
        routes = db.get_all_routes()
        return jsonify(
            {
                "routes": routes,
                "count": len(routes) if routes else 0,
                "status": "success"
            }
        )
    except Exception as e:
        logger.error(f"Error fetching routes: {str(e)}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/route/<int:route_id>", methods=["GET"])
def get_route_details(route_id):
    """Get details for a specific route"""
    if not DB_CONNECTED:
        return jsonify({"error": "Database not connected"}), 503

    try:
        route = db.get_route_info(route_id)
        if route:
            return jsonify({"route": route, "status": "success"})
        else:
            return jsonify({"error": "Route not found"}), 404
    except Exception as e:
        logger.error(f"Error fetching route details: {str(e)}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/historical/<int:route_id>", methods=["GET"])
def get_historical_data(route_id):
    """Get historical crowd data for a route"""
    if not DB_CONNECTED:
        return jsonify({"error": "Database not connected"}), 503

    try:
        days = request.args.get("days", 7, type=int)
        data = db.get_crowd_data(route_id, days)

        return jsonify(
            {
                "route_id": route_id,
                "data": data,
                "count": len(data) if data else 0,
                "status": "success"
            }
        )
    except Exception as e:
        logger.error(f"Error fetching historical data: {str(e)}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/analytics", methods=["GET"])
def get_analytics():
    """Get analytics summary"""
    if not DB_CONNECTED:
        return jsonify({"error": "Database not connected"}), 503

    try:
        performance = db.get_route_performance()
        alerts = db.get_active_alerts()

        return jsonify(
            {
                "route_performance": performance,
                "active_alerts": alerts,
                "status": "success"
            }
        )
    except Exception as e:
        logger.error(f"Error fetching analytics: {str(e)}")
        return jsonify({"error": str(e)}), 400


@app.route("/api/alerts/active", methods=["GET"])
def get_active_alerts():
    """Get active alerts"""
    if not DB_CONNECTED:
        return jsonify({"error": "Database not connected"}), 503

    try:
        alerts = db.get_active_alerts()
        return jsonify(
            {
                "alerts": alerts,
                "count": len(alerts) if alerts else 0,
                "status": "success"
            }
        )
    except Exception as e:
        logger.error(f"Error fetching alerts: {str(e)}")
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    logger.info("Starting Bus Crowd Prediction API")
    logger.info(f"Database Status: {'Connected' if DB_CONNECTED else 'Disconnected'}")
    logger.info(f"Model Status: {'Loaded' if MODEL_LOADED else 'Not Loaded'}")
    
    try:
        app.run(
            host=API_CONFIG["host"],
            port=API_CONFIG["port"],
            debug=API_CONFIG["debug"],
        )
    finally:
        if DB_CONNECTED and db:
            db.disconnect()
            logger.info("Database connection closed")
