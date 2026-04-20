# Getting Started Guide

## Quick Setup (5 minutes)

### Prerequisites
- Python 3.8+
- MySQL 8.0+
- Git (optional)

### Step 1: Clone/Download Project
```bash
cd path/to/LACAL_BUS_CROWD_PREDECTION
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Environment
- **Windows**: `venv\Scripts\activate`
- **macOS/Linux**: `source venv/bin/activate`

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Database Setup

#### Option A: Using MySQL Command Line
```bash
mysql -u root -p < database/schema.sql
mysql -u root -p bus_crowd_prediction < database/sample_data.sql
```

#### Option B: Create User (Recommended)
```sql
CREATE USER 'bus_app'@'localhost' IDENTIFIED BY 'bus_password';
GRANT ALL PRIVILEGES ON bus_crowd_prediction.* TO 'bus_app'@'localhost';
FLUSH PRIVILEGES;
```

Update `.env` file with:
```
DB_HOST=localhost
DB_USER=bus_app
DB_PASSWORD=bus_password
DB_NAME=bus_crowd_prediction
```

### Step 6: Run Application
```bash
python main.py
```

Open browser: `http://localhost:5000`

---

## Detailed Setup Guide

### Python Environment Setup

#### 1. Virtual Environment (Recommended)
```bash
# Create
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Deactivate
deactivate
```

#### 2. Install Dependencies
```bash
pip install -r requirements.txt

# Or install individually
pip install numpy pandas scikit-learn
pip install tensorflow keras
pip install flask flask-cors
pip install mysql-connector-python
```

#### 3. Verify Installation
```bash
python -c "import flask, sklearn, mysql.connector; print('All dependencies installed!')"
```

### Database Setup

#### 1. Create Database
```bash
mysql -u root -p

mysql> CREATE DATABASE bus_crowd_prediction;
mysql> USE bus_crowd_prediction;
mysql> SOURCE database/schema.sql;
mysql> SOURCE database/sample_data.sql;
mysql> SHOW TABLES;
mysql> EXIT;
```

#### 2. Verify Data
```bash
mysql -u root -p bus_crowd_prediction
mysql> SELECT COUNT(*) FROM bus_routes;
mysql> SELECT COUNT(*) FROM crowd_data;
mysql> SELECT COUNT(*) FROM users;
```

#### 3. Create Application User
```bash
mysql -u root -p

mysql> CREATE USER 'bus_app'@'localhost' IDENTIFIED BY 'secure_password_here';
mysql> GRANT SELECT, INSERT, UPDATE, DELETE ON bus_crowd_prediction.* 
       TO 'bus_app'@'localhost';
mysql> FLUSH PRIVILEGES;
mysql> EXIT;
```

### Configuration

#### 1. Environment Variables
Create `.env` file:
```env
# Database Configuration
DB_HOST=localhost
DB_USER=bus_app
DB_PASSWORD=secure_password_here
DB_NAME=bus_crowd_prediction

# API Configuration  
API_DEBUG=True
API_PORT=5000

# Model Configuration
MODEL_PATH=models/random_forest.joblib
SCALER_PATH=models/scaler.joblib
```

#### 2. Configuration File
Modify `src/config.py` as needed:
```python
# Update paths, model settings, API parameters
PROJECT_ROOT = Path(__file__).parent.parent
```

### Running the Application

#### 1. Start Backend
```bash
# Ensure virtual environment is activated
python main.py

# Output:
# WARNING in app.run(): This is a development server...
# Running on http://127.0.0.1:5000
```

#### 2. Access Frontend
- **Browser**: Open `http://localhost:5000`
- **Frontend Page**: Interactive prediction interface

#### 3. Test API
```bash
# Using curl
curl -X GET http://localhost:5000/api/health

# Expected response:
# {"status": "healthy", "model_loaded": true, ...}
```

### API Testing

#### Test Prediction Endpoint
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "hour": 8,
    "day_of_week": 1,
    "day_of_month": 20,
    "weather_condition": "sunny",
    "temperature": 25,
    "route_id": 1
  }'
```

#### Test Routes Endpoint
```bash
curl -X GET http://localhost:5000/api/routes
```

#### Test Historical Data
```bash
curl -X GET "http://localhost:5000/api/historical/1?days=7"
```

---

## Project Structure Overview

```
workspace/
├── frontend/              # Web Interface
│   ├── index.html        # Main page
│   ├── css/              # Stylesheets
│   └── js/               # JavaScript files
├── src/                  # Python backend
│   ├── config.py         # Settings
│   ├── data_processing.py
│   ├── model_training.py
│   ├── prediction.py
│   └── database.py
├── database/             # SQL scripts
│   ├── schema.sql
│   └── sample_data.sql
├── models/               # Trained ML models
├── main.py               # Flask app entry point
├── requirements.txt      # Python dependencies
└── README.md            # Documentation
```

---

## Common Tasks

### Train a New Model
```bash
python
>>> from src.model_training import ModelTrainer
>>> from src.data_processing import DataProcessor
>>> 
>>> processor = DataProcessor()
>>> processor.load_data("bus_data.csv")
>>> processor.handle_missing_values()
>>> processor.remove_duplicates()
>>> 
>>> trainer = ModelTrainer()
>>> trainer.prepare_data(X, y)
>>> trainer.train_random_forest()
>>> trainer.save_model("random_forest")
>>> trainer.save_scaler()
```

### Load Existing Data
```bash
python
>>> from src.data_processing import DataProcessor
>>> processor = DataProcessor()
>>> data = processor.load_data("processed_data.csv")
>>> processor.get_data_summary()
```

### Check Database
```bash
mysql -u root -p bus_crowd_prediction
mysql> SELECT * FROM bus_routes;
mysql> SELECT * FROM predictions LIMIT 5;
mysql> SELECT AVG(accuracy) FROM predictions;
```

### View Logs
```bash
# Check recent API logs
mysql -u root -p -e "SELECT endpoint, response_status, response_time_ms FROM bus_crowd_prediction.api_logs LIMIT 10;"

# Check model performance
mysql -u root -p -e "SELECT * FROM bus_crowd_prediction.model_performance;"
```

### Stop Application
```bash
# Ctrl+C in terminal where Flask is running
# Or: pkill -f "flask run"
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution**: Install requirements
```bash
pip install -r requirements.txt
```

### Issue: "MySQL connection failed"
**Solution**: Check database is running
```bash
# Windows: Services -> MySQL80
# macOS: brew services start mysql-server
# Linux: sudo systemctl start mysql
```

### Issue: "Address already in use" on port 5000
**Solution**: Change port in config or kill existing process
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :5000
kill -9 <PID>
```

### Issue: "Database 'bus_crowd_prediction' does not exist"
**Solution**: Re-run database setup
```bash
mysql -u root -p < database/schema.sql
mysql -u root -p bus_crowd_prediction < database/sample_data.sql
```

### Issue: Frontend shows "Cannot connect to backend"
**Solution**: 
1. Ensure Flask is running: `python main.py`
2. Check CORS is enabled in main.py
3. Verify API URL in frontend/js/api.js

---

## Next Steps

1. **Explore Frontend**: Open `http://localhost:5000` and test predictions
2. **Check Database**: View tables and sample data
3. **Review Code**: Study the modules and their interactions
4. **Train Models**: Prepare your own data and train custom models
5. **Deploy**: Follow production deployment guide

---

## Additional Resources

- [ARCHITECTURE.md](ARCHITECTURE.md) - System design and architecture
- [database/README.md](database/README.md) - Database documentation
- [README.md](README.md) - Main project documentation
- Flask docs: https://flask.palletsprojects.com/
- scikit-learn: https://scikit-learn.org/
- MySQL: https://dev.mysql.com/doc/
