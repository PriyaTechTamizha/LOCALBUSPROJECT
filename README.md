# Local Bus Crowd Prediction System

## Overview
The Local Bus Crowd Prediction System is a machine learning-based solution for predicting passenger crowd levels on bus routes. This system analyzes historical data patterns, temporal features, and contextual information to provide accurate crowd predictions.

## Key Features
- **Data Processing**: Automated data cleaning and preprocessing pipeline
- **Feature Engineering**: Advanced feature extraction from temporal and contextual data
- **Multiple Models**: Support for various ML algorithms (Random Forest, Gradient Boosting, Neural Networks)
- **Model Evaluation**: Comprehensive evaluation metrics and cross-validation
- **Prediction API**: Flask-based REST API for real-time predictions
- **Visualization**: Data exploration and model performance dashboards

## Project Structure
```
LACAL_BUS_CROWD_PREDECTION/
├── src/                          # Source code
│   ├── __init__.py
│   ├── config.py                # Configuration
│   ├── data_processing.py        # Data preprocessing
│   ├── feature_engineering.py    # Feature creation
│   ├── model_training.py         # Model training
│   ├── prediction.py             # Prediction engine
│   └── utils.py                  # Utility functions
├── data/                         # Data directory
│   ├── raw/                      # Raw datasets
│   └── processed/                # Processed datasets
├── models/                       # Trained models
├── notebooks/                    # Jupyter notebooks
├── tests/                        # Unit tests
├── requirements.txt              # Python dependencies
├── setup.py                      # Package setup
└── README.md                     # Documentation
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Steps
1. Clone or download the project
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the environment:
   - **Windows**: `venv\Scripts\activate`
   - **macOS/Linux**: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Data Preparation
1. Place raw data in `data/raw/`
2. Run preprocessing:
   ```bash
   python -m src.data_processing
   ```

### Model Training
```bash
python -m src.model_training
```

### Making Predictions
```bash
python -m src.prediction
```

### Running the API
```bash
python main.py
```
The API will be available at `http://localhost:5000`

## API Endpoints

### Predict Crowd Level
- **POST** `/api/predict`
- **Input**: JSON with features (time, route, date, weather_condition, etc.)
- **Output**: Crowd level prediction

Example:
```json
{
  "hour": 8,
  "day_of_week": 1,
  "route_id": 5,
  "weather_condition": "sunny",
  "temperature": 25
}
```

## Model Performance
Models are evaluated using:
- Mean Absolute Error (MAE)
- Root Mean Square Error (RMSE)
- R² Score
- Cross-validation scores

## Development

### Running Tests
```bash
pytest tests/
```

### Code Quality
```bash
black src/
flake8 src/
```

## Contributing
1. Create a feature branch
2. Make changes
3. Run tests
4. Submit pull request

## License
MIT License

## Contact
For questions or support, please open an issue in the repository.
