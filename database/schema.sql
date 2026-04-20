-- Local Bus Crowd Prediction System Database Schema
-- SQL Database Setup for the application

-- Create database
CREATE DATABASE IF NOT EXISTS bus_crowd_prediction;
USE bus_crowd_prediction;

-- Users Table
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100),
    role ENUM('admin', 'user', 'analyst') DEFAULT 'user',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Bus Routes Table
CREATE TABLE IF NOT EXISTS bus_routes (
    route_id INT PRIMARY KEY,
    route_name VARCHAR(100) NOT NULL,
    start_location VARCHAR(150),
    end_location VARCHAR(150),
    total_stops INT,
    route_type ENUM('local', 'express', 'rapid') DEFAULT 'local',
    average_duration FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Bus Stops Table
CREATE TABLE IF NOT EXISTS bus_stops (
    stop_id INT AUTO_INCREMENT PRIMARY KEY,
    route_id INT NOT NULL,
    stop_name VARCHAR(100),
    stop_sequence INT,
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (route_id) REFERENCES bus_routes(route_id) ON DELETE CASCADE,
    INDEX idx_route_id (route_id)
);

-- Historical Crowd Data Table
CREATE TABLE IF NOT EXISTS crowd_data (
    data_id INT AUTO_INCREMENT PRIMARY KEY,
    route_id INT NOT NULL,
    date DATE NOT NULL,
    hour INT NOT NULL CHECK (hour >= 0 AND hour < 24),
    day_of_week INT CHECK (day_of_week >= 0 AND day_of_week < 7),
    crowd_level INT,
    capacity INT,
    occupancy_rate FLOAT,
    weather_condition VARCHAR(50),
    temperature FLOAT,
    humidity FLOAT,
    wind_speed FLOAT,
    precipitation FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (route_id) REFERENCES bus_routes(route_id) ON DELETE CASCADE,
    INDEX idx_route_date (route_id, date),
    INDEX idx_hour (hour),
    UNIQUE KEY unique_route_date_hour (route_id, date, hour)
);

-- Predictions Table
CREATE TABLE IF NOT EXISTS predictions (
    prediction_id INT AUTO_INCREMENT PRIMARY KEY,
    route_id INT NOT NULL,
    prediction_date DATE NOT NULL,
    prediction_hour INT NOT NULL,
    predicted_crowd_level FLOAT,
    confidence_score FLOAT,
    actual_crowd_level INT,
    accuracy FLOAT,
    user_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (route_id) REFERENCES bus_routes(route_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE SET NULL,
    INDEX idx_route_date (route_id, prediction_date),
    INDEX idx_created_at (created_at)
);

-- Model Performance Log Table
CREATE TABLE IF NOT EXISTS model_performance (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    model_name VARCHAR(100),
    model_version VARCHAR(50),
    training_date TIMESTAMP,
    accuracy FLOAT,
    mae FLOAT,
    rmse FLOAT,
    r2_score FLOAT,
    training_samples INT,
    test_samples INT,
    features_used TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Alerts and Notifications Table
CREATE TABLE IF NOT EXISTS alerts (
    alert_id INT AUTO_INCREMENT PRIMARY KEY,
    route_id INT NOT NULL,
    alert_type ENUM('high_crowd', 'low_availability', 'weather_warning', 'delay') DEFAULT 'high_crowd',
    alert_message TEXT,
    severity ENUM('low', 'medium', 'high', 'critical') DEFAULT 'medium',
    is_resolved BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved_at TIMESTAMP,
    FOREIGN KEY (route_id) REFERENCES bus_routes(route_id) ON DELETE CASCADE,
    INDEX idx_route_created (route_id, created_at)
);

-- API Logs Table
CREATE TABLE IF NOT EXISTS api_logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    endpoint VARCHAR(255),
    method VARCHAR(10),
    user_id INT,
    request_data JSON,
    response_status INT,
    response_time_ms INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE SET NULL,
    INDEX idx_created_at (created_at),
    INDEX idx_endpoint (endpoint)
);

-- Analytics Summary Table
CREATE TABLE IF NOT EXISTS analytics_summary (
    summary_id INT AUTO_INCREMENT PRIMARY KEY,
    route_id INT NOT NULL,
    date DATE NOT NULL,
    avg_crowd_level FLOAT,
    peak_hour INT,
    peak_crowd_level INT,
    min_crowd_level INT,
    max_crowd_level INT,
    total_passengers INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (route_id) REFERENCES bus_routes(route_id) ON DELETE CASCADE,
    UNIQUE KEY unique_route_date (route_id, date),
    INDEX idx_route_date (route_id, date)
);

-- Create Indexes for optimization
CREATE INDEX idx_predictions_route ON predictions(route_id);
CREATE INDEX idx_crowd_data_route ON crowd_data(route_id);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_crowds_hour_dow ON crowd_data(hour, day_of_week);

-- Create Views for common queries

-- View: Daily Average Crowd Levels
CREATE VIEW daily_crowd_average AS
SELECT 
    route_id,
    DATE(created_at) as date,
    AVG(crowd_level) as avg_crowd,
    MAX(crowd_level) as max_crowd,
    MIN(crowd_level) as min_crowd,
    COUNT(*) as data_points
FROM crowd_data
GROUP BY route_id, DATE(created_at);

-- View: Hourly Trend Analysis
CREATE VIEW hourly_trend AS
SELECT 
    route_id,
    hour,
    AVG(crowd_level) as avg_crowd,
    STDDEV(crowd_level) as crowd_std,
    COUNT(*) as sample_count
FROM crowd_data
GROUP BY route_id, hour;

-- View: Route Performance
CREATE VIEW route_performance AS
SELECT 
    r.route_id,
    r.route_name,
    ROUND(AVG(cd.crowd_level), 2) as avg_crowd,
    COUNT(DISTINCT DATE(cd.created_at)) as days_tracked,
    ROUND(AVG(p.accuracy), 2) as avg_prediction_accuracy
FROM bus_routes r
LEFT JOIN crowd_data cd ON r.route_id = cd.route_id
LEFT JOIN predictions p ON r.route_id = p.route_id
GROUP BY r.route_id, r.route_name;
