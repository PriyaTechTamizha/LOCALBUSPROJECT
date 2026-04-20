# Project Architecture

## System Overview

The Local Bus Crowd Prediction System is a full-stack web application that uses machine learning to predict passenger crowd levels on bus routes. The system consists of three main layers:

### Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                       FRONTEND LAYER                             │
│         (HTML/CSS/JavaScript - Web Interface)                   │
│  ├─ User Input Forms (Route, Time, Weather, etc.)               │
│  ├─ Real-time Predictions Display                               │
│  ├─ Analytics Dashboard                                         │
│  └─ Responsive Design (Mobile, Tablet, Desktop)                 │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/REST API
┌────────────────────────▼────────────────────────────────────────┐
│                       API LAYER (Flask)                          │
│         Backend REST API - main.py                              │
│  ├─ /api/predict         - Single prediction                    │
│  ├─ /api/batch-predict   - Multiple predictions                 │
│  ├─ /api/routes          - List available routes                │
│  ├─ /api/historical/     - Historical data retrieval            │
│  ├─ /api/analytics       - Analytics & statistics               │
│  └─ /api/health          - System health check                  │
└────┬───────────────┬──────────────────────────────────────────┬─┘
     │               │                                          │
     │               │                                          │
┌────▼──────────┐  ┌▼──────────────────┐                 ┌──────▼──────┐
│  ML Models    │  │ Data Processing   │                │   DATABASE  │
│   (Python)    │  │     (Python)      │                │   (MySQL)   │
│               │  │                   │                │             │
├─ Random Forest│  ├─ Data Cleaning   │                ├─ Users      │
├─ Grad Boost  │  ├─ Feature Eng.    │                ├─ Routes     │
├─ Neural Net  │  ├─ Normalization   │                ├─ Crowd Data │
│               │  └─ Preprocessing   │                ├─ Predictions│
└───────────────┘  └───────────────────┘                └─────────────┘
```

## Technology Stack

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Styling, Grid, Flexbox, Responsive Design
- **JavaScript (ES6+)**: 
  - API service module (fetch API)
  - DOM manipulation
  - Event handling
  - Form validation

### Backend (Python)
- **Framework**: Flask (lightweight web framework)
- **ML Libraries**: 
  - scikit-learn (Random Forest, Gradient Boosting)
  - TensorFlow/Keras (Neural Networks)
  - NumPy, Pandas (Data processing)
- **Database**: mysql-connector-python
- **Utilities**: joblib, python-dotenv, pyyaml

### Database
- **DBMS**: MySQL 8.0+
- **Tables**: 9 main tables
- **Views**: 3 performance views
- **Indexes**: Optimized for common queries

## Project Structure

```
LACAL_BUS_CROWD_PREDECTION/
│
├── frontend/                          # Frontend Components
│   ├── index.html                     # Main webpage
│   ├── css/
│   │   ├── style.css                 # Main styles
│   │   └── responsive.css            # Mobile responsive styles
│   ├── js/
│   │   ├── api.js                    # API service module
│   │   └── main.js                   # Application logic
│   └── assets/                        # Images, icons, etc.
│
├── src/                               # Python Source Code
│   ├── __init__.py
│   ├── config.py                      # Configuration settings
│   ├── data_processing.py             # Data cleaning & preprocessing
│   ├── feature_engineering.py         # Feature creation
│   ├── model_training.py              # Model training & evaluation
│   ├── prediction.py                  # Prediction engine
│   ├── database.py                    # Database operations
│   └── utils.py                       # Utility functions
│
├── database/                          # Database Setup
│   ├── schema.sql                     # Table definitions
│   ├── sample_data.sql                # Sample data
│   └── README.md                      # Database docs
│
├── data/                              # Data Storage
│   ├── raw/                           # Raw datasets
│   └── processed/                     # Processed datasets
│
├── models/                            # Trained Models
│   ├── random_forest.joblib
│   ├── gradient_boosting.joblib
│   ├── neural_network.h5
│   └── scaler.joblib
│
├── notebooks/                         # Jupyter Notebooks
│   ├── data_exploration.ipynb
│   ├── model_training.ipynb
│   └── feature_analysis.ipynb
│
├── tests/                             # Unit Tests
│   ├── test_data_processing.py
│   ├── test_model_training.py
│   └── test_prediction.py
│
├── main.py                            # Flask Application Entry Point
├── requirements.txt                   # Python Dependencies
├── setup.py                           # Package Setup
├── .env.example                       # Environment Variables Template
├── .gitignore                         # Git Ignore Rules
├── README.md                          # General Documentation
└── ARCHITECTURE.md                    # This File
```

## Data Flow

### 1. Prediction Request Flow

```
User Input (Frontend)
        ↓
Fetch API Request (JavaScript)
        ↓
Flask API Receives POST /api/predict
        ↓
Parse & Validate Features
        ↓
Load Trained Model & Scaler
        ↓
Scale Features
        ↓
Generate Prediction
        ↓
JSON Response to Frontend
        ↓
Display Result (JavaScript)
```

### 2. Model Training Flow

```
Raw Data (CSV, Database)
        ↓
Data Processing (Cleaning, Handling Missing Values)
        ↓
Feature Engineering (Temporal, Cyclic, Lag, Rolling Features)
        ↓
Feature Normalization/Scaling
        ↓
Train/Test Split
        ↓
Train Multiple Models
        ↓
Evaluation & Cross-Validation
        ↓
Save Best Model & Scaler
        ↓
Store Performance Metrics in Database
```

### 3. Data Collection Flow

```
Real-time Sensors / Manual Input
        ↓
Data Validation
        ↓
Store in Database (crowd_data table)
        ↓
Update Analytics Summary
        ↓
Generate Alerts if Needed
        ↓
Available for Model Training/Predictions
```

## Key Components

### 1. Frontend Module (`frontend/`)
**Purpose**: User interface for system interaction
- **index.html**: Main page with navigation, forms, and dashboards
- **style.css**: Professional styling with gradients and animations
- **responsive.css**: Mobile-first responsive design
- **api.js**: Centralized API service for backend communication
- **main.js**: Event handling and DOM manipulation

### 2. ML Pipeline (`src/`)

#### data_processing.py
- Load data from CSV
- Handle missing values (mean, median, drop)
- Remove duplicates
- Handle outliers (IQR method)
- Normalize data

#### feature_engineering.py
- Temporal features (hour, day_of_week, month)
- Cyclic encoding (sin/cos for circular features)
- Lag features (time series history)
- Rolling window statistics
- Interaction features
- Statistical aggregations

#### model_training.py
- Linear Regression baseline
- Random Forest Regressor
- Gradient Boosting Regressor
- Model evaluation (MAE, RMSE, R²)
- Cross-validation
- Feature importance analysis

#### prediction.py
- Load trained models and scalers
- Make single predictions
- Make batch predictions
- Confidence scoring

### 3. Database Layer (`database/` & `src/database.py`)
- MySQL connection management
- CRUD operations
- Prepared statements for security
- Connection pooling
- Transaction management

### 4. API Layer (`main.py`)
Flask REST API with endpoints:
- `/api/predict` - Single prediction
- `/api/batch-predict` - Multiple predictions
- `/api/routes` - List routes
- `/api/route/<id>` - Route details
- `/api/historical/<id>` - Historical data
- `/api/analytics` - Analytics dashboard
- `/api/alerts/active` - Active alerts
- `/api/health` - System health

## Database Schema Highlights

### Key Tables

**crowd_data**: Historical crowd levels
- Indexed by route_id, date, hour
- Unique constraint on (route_id, date, hour)

**predictions**: Model predictions and accuracy
- Stores predicted vs actual values
- Tracks model performance over time

**bus_routes**: Route information
- Route ID, name, start/end locations
- Route type (local, express, rapid)

**model_performance**: ML model metrics
- Tracks accuracy, MAE, RMSE, R² score
- Version control for models

**alerts**: Active system alerts
- Route-specific, severity levels
- Automatic resolution tracking

### Performance Optimizations

1. **Indexes**: On frequently queried columns (route_id, date, hour)
2. **Views**: Pre-computed summaries for dashboard queries
3. **Partitioning**: By date for large historical datasets
4. **Caching**: API responses cached at application level

## Security Considerations

1. **Database Security**
   - Environment variables for credentials
   - SQL injection prevention (prepared statements)
   - Principle of least privilege (separate app user)

2. **API Security**
   - CORS enabled for frontend
   - Input validation on all endpoints
   - Rate limiting (recommended addition)
   - HTTPS in production

3. **Frontend Security**
   - Input sanitization
   - No sensitive data in local storage
   - CSRF protection (recommended)

## Deployment Architecture

### Development Environment
```
Local Machine
├── Frontend (served by Flask or separate dev server)
├── Backend (Flask dev server on localhost:5000)
└── Database (Local MySQL server)
```

### Production Environment
```
Web Server (Nginx/Apache)
    ↓
Application Server (Gunicorn + Flask)
    ↓
Load Balancer (optional)
    ↓
API Servers (multiple instances)
    ↓
Database Server (MySQL with replication)
```

## Performance Metrics

### Current Performance (Typical)
- **API Response Time**: 100-200ms per prediction
- **Model Inference Time**: 50-100ms
- **Database Query Time**: 10-50ms
- **Throughput**: ~100-500 predictions/second per instance

### Optimization Opportunities
1. Model quantization for faster inference
2. Redis caching for frequent queries
3. Batch prediction optimization
4. Database connection pooling
5. API response caching

## Monitoring & Logging

### Logs Generated
- API access logs (api_logs table)
- Model training logs
- Database operation logs
- Error and exception logs

### Metrics Tracked
- Model accuracy over time
- Prediction velocity
- API response times
- Database performance
- System resource usage

## Future Enhancements

1. **Real-time Updates**: WebSocket support for live data
2. **Advanced Analytics**: Anomaly detection, trend analysis
3. **Mobile App**: Native iOS/Android applications
4. **Distributed Computing**: Spark for large-scale data processing
5. **Deep Learning**: LSTM networks for time series prediction
6. **API Rate Limiting**: Protect from abuse
7. **User Authentication**: JWT tokens, role-based access
8. **Notifications**: Email/SMS alerts for high-crowd predictions

## References & Resources

- Flask Documentation: https://flask.palletsprojects.com/
- scikit-learn: https://scikit-learn.org/
- MySQL Documentation: https://dev.mysql.com/doc/
- JavaScript Fetch API: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API
- REST API Best Practices: https://restfulapi.net/
