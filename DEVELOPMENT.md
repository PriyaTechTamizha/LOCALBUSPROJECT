# Development & Contribution Guide

## Development Environment Setup

### Prerequisites
- Python 3.8+
- MySQL 8.0+
- Git
- VS Code or preferred IDE
- Postman or curl for API testing

### Development Tools Installation

#### 1. Install Development Dependencies
```bash
pip install -r requirements.txt
pip install pytest pytest-cov black flake8 jupyter
```

#### 2. Code Formatting & Linting
```bash
# Format code with Black
black src/

# Check code style with Flake8
flake8 src/

# Check specific file
flake8 src/model_training.py
```

---

## Working with the Codebase

### Project Modules

#### 1. Data Processing Module (`src/data_processing.py`)
**Responsibilities**:
- Load data from various sources
- Handle missing values
- Remove duplicates
- Detect and handle outliers
- Normalize data

**Example Usage**:
```python
from src.data_processing import DataProcessor

processor = DataProcessor()
processor.load_data("bus_crowd_data.csv")
processor.handle_missing_values(strategy="mean")
processor.remove_duplicates()
processor.handle_outliers()
processor.normalize_data()
processor.save_processed_data("processed_data.csv")
```

#### 2. Feature Engineering Module (`src/feature_engineering.py`)
**Responsibilities**:
- Extract temporal features
- Create cyclic encodings
- Generate lag features
- Compute rolling statistics
- Create interaction features

**Example Usage**:
```python
from src.feature_engineering import FeatureEngineer

fe = FeatureEngineer()
fe.set_data(dataframe)
fe.create_temporal_features("datetime")
fe.create_cyclic_features()
fe.create_lag_features("crowd_level", lags=[1, 7, 24])
engineered_data = fe.get_engineered_data()
```

#### 3. Model Training Module (`src/model_training.py`)
**Responsibilities**:
- Prepare train/test data
- Train multiple model types
- Evaluate model performance
- Perform cross-validation
- Save trained models

**Example Usage**:
```python
from src.model_training import ModelTrainer
import pandas as pd

trainer = ModelTrainer(test_size=0.2)
X = pd.read_csv("features.csv")
y = pd.read_csv("target.csv")

trainer.prepare_data(X, y)
trainer.train_random_forest(n_estimators=100)
trainer.train_gradient_boosting()

trainer.save_model("random_forest")
trainer.save_scaler()

scores = trainer.cross_validate("random_forest", cv=5)
```

#### 4. Prediction Module (`src/prediction.py`)
**Responsibilities**:
- Load trained models
- Make single predictions
- Make batch predictions
- Provide confidence scores

**Example Usage**:
```python
from src.prediction import CrowdPredictor

predictor = CrowdPredictor("random_forest.joblib", "scaler.joblib")
features = [8, 1, 20, 22]  # hour, dow, day_of_month, temperature
prediction = predictor.predict(features)
print(f"Predicted crowd level: {prediction:.2f}%")
```

#### 5. Database Module (`src/database.py`)
**Responsibilities**:
- Manage database connections
- Execute queries safely
- Insert crowd data
- Store predictions
- Log API calls

**Example Usage**:
```python
from src.database import DatabaseConnection

db = DatabaseConnection()
db.connect()

# Get all routes
routes = db.get_all_routes()

# Insert crowd data
db.insert_crowd_data(
    route_id=1,
    date="2026-04-20",
    hour=8,
    day_of_week=1,
    crowd_level=85,
    capacity=100,
    weather_condition="sunny",
    temperature=25
)

db.disconnect()
```

---

## API Development

### Adding New Endpoints

#### Example: Add Route Analytics Endpoint
```python
@app.route("/api/route/<int:route_id>/analytics", methods=["GET"])
def get_route_analytics(route_id):
    """Get detailed analytics for a specific route"""
    try:
        # Calculate metrics
        data = db.get_crowd_data(route_id, days=30)
        
        if not data:
            return jsonify({"error": "No data available"}), 404
        
        df = pd.DataFrame(data)
        analytics = {
            "route_id": route_id,
            "avg_crowd": float(df['crowd_level'].mean()),
            "peak_hour": int(df.loc[df['crowd_level'].idxmax(), 'hour']),
            "weekly_patterns": df.groupby('day_of_week')['crowd_level'].mean().to_dict(),
            "hourly_patterns": df.groupby('hour')['crowd_level'].mean().to_dict()
        }
        
        return jsonify(analytics)
    except Exception as e:
        logger.error(str(e))
        return jsonify({"error": str(e)}), 400
```

### Testing API Endpoints

#### Using curl
```bash
# Test single prediction
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"hour": 8, "day_of_week": 1, "day_of_month": 20, "weather_condition": "sunny", "temperature": 25, "route_id": 1}'

# Get all routes
curl -X GET http://localhost:5000/api/routes

# Get specific route details
curl -X GET http://localhost:5000/api/route/1
```

#### Using Python Requests
```python
import requests
import json

api_url = "http://localhost:5000/api"

# Make prediction
prediction_data = {
    "hour": 8,
    "day_of_week": 1,
    "day_of_month": 20,
    "weather_condition": "sunny",
    "temperature": 25,
    "route_id": 1
}

response = requests.post(
    f"{api_url}/predict",
    json=prediction_data,
    headers={"Content-Type": "application/json"}
)

print(response.json())
```

---

## Frontend Development

### Adding New UI Components

#### Example: Add Crowd Level Gauge
```html
<!-- In index.html -->
<div class="gauge-container">
    <div class="gauge">
        <svg viewBox="0 0 200 200">
            <!-- SVG gauge implementation -->
        </svg>
        <div class="gauge-label" id="gaugeValue">--</div>
    </div>
</div>
```

#### CSS for Gauge
```css
.gauge-container {
    display: flex;
    justify-content: center;
    align-items: center;
}

.gauge {
    position: relative;
    width: 150px;
    height: 150px;
}

.gauge-label {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    font-size: 24px;
    font-weight: bold;
}
```

#### JavaScript Update
```javascript
function updateGauge(crowdLevel) {
    const gauge = document.getElementById("gaugeValue");
    gauge.textContent = crowdLevel.toFixed(0) + "%";
    
    // Update gauge color based on level
    const gaugeContainer = document.querySelector(".gauge-container");
    if (crowdLevel < 30) {
        gaugeContainer.style.color = "green";
    } else if (crowdLevel < 70) {
        gaugeContainer.style.color = "orange";
    } else {
        gaugeContainer.style.color = "red";
    }
}
```

---

## Testing

### Unit Tests

#### Test Data Processing
```python
# tests/test_data_processing.py
import pytest
from src.data_processing import DataProcessor

def test_load_data():
    processor = DataProcessor()
    data = processor.load_data("test_data.csv")
    assert data is not None
    assert len(data) > 0

def test_handle_missing_values():
    processor = DataProcessor()
    # Test missing value handling
    assert processor.raw_data['column'].isna().sum() == 0
```

#### Run Tests
```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_data_processing.py

# Run specific test
pytest tests/test_data_processing.py::test_load_data -v
```

### Integration Tests

#### API Testing
```python
def test_predict_endpoint():
    response = app.test_client().post(
        '/api/predict',
        json={
            "hour": 8,
            "day_of_week": 1,
            "day_of_month": 20,
            "weather_condition": "sunny",
            "temperature": 25,
            "route_id": 1
        }
    )
    assert response.status_code == 200
    assert 'prediction' in response.json
```

---

## Database Development

### Adding New Tables

```sql
-- New table example
CREATE TABLE IF NOT EXISTS feedback (
    feedback_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    route_id INT,
    rating INT (1-5),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (route_id) REFERENCES bus_routes(route_id)
);
```

### Adding New Views

```sql
-- Useful summary view
CREATE VIEW weekly_summary AS
SELECT 
    route_id,
    WEEK(date) as week,
    AVG(crowd_level) as avg_crowd,
    MAX(crowd_level) as peak
FROM crowd_data
GROUP BY route_id, WEEK(date);
```

### Query Optimization

```sql
-- Add indexes for frequently searched columns
CREATE INDEX idx_crowd_route_hour ON crowd_data(route_id, hour);
CREATE INDEX idx_prediction_date ON predictions(prediction_date);

-- Analyze query performance
EXPLAIN SELECT * FROM crowd_data WHERE route_id = 1 AND hour = 8;
```

---

## Version Control

### Git Workflow

```bash
# Create feature branch
git checkout -b feature/add-analytics-view

# Make changes and commit
git add .
git commit -m "Add analytics view for route statistics"

# Push to repository
git push origin feature/add-analytics-view

# Create pull request and merge after review
```

### Commit Message Guidelines
```
feat: Add new features
fix: Bug fixes
docs: Documentation changes
style: Code style changes (formatting)
refactor: Code refactoring
test: Adding tests
chore: Maintenance tasks
```

---

## Performance Optimization

### Backend Optimization

```python
# Use connection pooling
from mysql.connector import pooling

dbconfig = {
    "host": "localhost",
    "user": "bus_app",
    "password": "password",
    "database": "bus_crowd_prediction"
}

pool = pooling.MySQLConnectionPool(pool_name="mypool", **dbconfig)

# Cache frequently accessed data
from functools import lru_cache

@lru_cache(maxsize=128)
def get_routes_cached():
    return db.get_all_routes()
```

### Frontend Optimization

```javascript
// Lazy load images
<img loading="lazy" src="image.jpg" alt="description">

// Debounce API calls
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Use for form input
document.getElementById("search").addEventListener("input", 
    debounce(performSearch, 300)
);
```

### Database Optimization

```sql
-- Use EXPLAIN for query analysis
EXPLAIN SELECT * FROM crowd_data WHERE route_id = 1 AND date > '2026-01-01';

-- Add appropriate indexes
CREATE INDEX idx_compound ON crowd_data(route_id, date, hour);

-- Use LIMIT for large datasets
SELECT * FROM crowd_data LIMIT 1000 OFFSET 5000;
```

---

## Debugging

### Python Debugging

```bash
# Use pdb debugger
python -m pdb main.py

# Or insert breakpoint in code
import pdb; pdb.set_trace()

# Or use debugger in VS Code
# Set breakpoints and press F5
```

### Frontend Debugging

```javascript
// Browser console
console.log("Debug message");
console.error("Error message");
console.table(data);

// Use debugger statement
debugger; // Execution pauses here

// Check network requests
// F12 -> Network tab
```

### Database Debugging

```sql
-- Check slow queries
SET SESSION sql_mode = 'TRADITIONAL';
SHOW PROCESSLIST;
KILL <process_id>;

-- View query execution plan
EXPLAIN EXTENDED SELECT ...;
```

---

## Documentation

### Code Documentation Standards

```python
def function_name(param1, param2):
    """
    Brief description of what function does.
    
    Args:
        param1 (type): Description of param1
        param2 (type): Description of param2
    
    Returns:
        type: Description of return value
    
    Raises:
        Exception: When X happens
    
    Example:
        >>> result = function_name(arg1, arg2)
        >>> print(result)
    """
    pass
```

---

## Performance Benchmarking

```python
import time

# Time function execution
start = time.time()
prediction = predictor.predict(features)
elapsed = time.time() - start
print(f"Prediction took {elapsed*1000:.2f}ms")

# Profile code
import cProfile
cProfile.run('predictor.predict(features)')
```

---

For more information, see [ARCHITECTURE.md](ARCHITECTURE.md)
