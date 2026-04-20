-- Sample Data for Testing and Development

USE bus_crowd_prediction;

-- Insert Sample Users
INSERT INTO users (username, email, password_hash, full_name, role) VALUES
('admin', 'admin@example.com', 'hashed_password_here', 'Admin User', 'admin'),
('analyst1', 'analyst1@example.com', 'hashed_password_here', 'Data Analyst', 'analyst'),
('user1', 'user1@example.com', 'hashed_password_here', 'Regular User', 'user');

-- Insert Sample Bus Routes
INSERT INTO bus_routes (route_id, route_name, start_location, end_location, total_stops, route_type, average_duration) VALUES
(1, 'Route 1', 'Central Station', 'Airport Terminal', 25, 'express', 45.5),
(2, 'Route 2', 'Downtown Plaza', 'Shopping Mall', 15, 'local', 35.0),
(3, 'Route 3', 'University Campus', 'Business District', 20, 'rapid', 40.0),
(4, 'Route 4', 'Residential Area', 'Train Station', 18, 'local', 30.5),
(5, 'Route 5', 'Beach', 'City Center', 22, 'rapid', 50.0);

-- Insert Sample Bus Stops
INSERT INTO bus_stops (route_id, stop_name, stop_sequence, latitude, longitude) VALUES
(1, 'Central Station', 1, 40.7128, -74.0060),
(1, 'Market Square', 2, 40.7150, -74.0100),
(1, 'Airport Terminal', 25, 40.7200, -74.0050),
(2, 'Downtown Plaza', 1, 40.7160, -74.0090),
(2, 'Shopping Mall', 15, 40.7250, -74.0110);

-- Insert Sample Crowd Data
INSERT INTO crowd_data (route_id, date, hour, day_of_week, crowd_level, capacity, occupancy_rate, weather_condition, temperature, humidity, wind_speed, precipitation) VALUES
(1, '2026-04-19', 8, 0, 85, 100, 0.85, 'sunny', 22.5, 65, 5.2, 0),
(1, '2026-04-19', 10, 0, 45, 100, 0.45, 'sunny', 23.0, 62, 5.5, 0),
(1, '2026-04-19', 12, 0, 65, 100, 0.65, 'cloudy', 24.0, 68, 6.0, 0),
(1, '2026-04-19', 18, 0, 92, 100, 0.92, 'cloudy', 22.0, 70, 4.5, 0),
(2, '2026-04-19', 9, 0, 55, 80, 0.69, 'sunny', 23.0, 63, 5.0, 0),
(2, '2026-04-19', 14, 0, 72, 80, 0.90, 'sunny', 25.0, 55, 6.5, 0),
(2, '2026-04-19', 20, 0, 48, 80, 0.60, 'cloudy', 21.0, 72, 4.0, 0),
(3, '2026-04-19', 7, 0, 78, 120, 0.65, 'sunny', 21.5, 66, 4.8, 0),
(3, '2026-04-19', 17, 0, 98, 120, 0.82, 'cloudy', 23.5, 69, 5.3, 0),
(4, '2026-04-19', 11, 0, 62, 90, 0.69, 'sunny', 24.5, 60, 6.2, 0),
(1, '2026-04-18', 8, 6, 80, 100, 0.80, 'rainy', 20.0, 75, 8.0, 2.5),
(1, '2026-04-18', 14, 6, 55, 100, 0.55, 'rainy', 20.5, 80, 7.5, 2.0),
(2, '2026-04-18', 9, 6, 48, 80, 0.60, 'rainy', 19.5, 78, 8.5, 3.0);

-- Insert Sample Model Performance Logs
INSERT INTO model_performance (model_name, model_version, training_date, accuracy, mae, rmse, r2_score, training_samples, test_samples, features_used, notes) VALUES
('Random Forest', '1.0', '2026-04-15 10:30:00', 0.87, 8.5, 11.2, 0.84, 5000, 1000, 'hour, day_of_week, temperature, weather, route_id', 'Initial model training'),
('Gradient Boosting', '1.0', '2026-04-15 12:00:00', 0.89, 7.8, 10.5, 0.86, 5000, 1000, 'hour, day_of_week, temperature, weather, route_id', 'Better performance than RF'),
('Neural Network', '1.0', '2026-04-15 14:30:00', 0.85, 9.2, 12.1, 0.82, 5000, 1000, 'hour, day_of_week, temperature, weather, route_id', 'Needs more tuning');

-- Insert Sample Predictions
INSERT INTO predictions (route_id, prediction_date, prediction_hour, predicted_crowd_level, confidence_score, actual_crowd_level, accuracy, user_id) VALUES
(1, '2026-04-20', 8, 84.5, 0.87, 85, 0.99, 1),
(1, '2026-04-20', 10, 46.2, 0.84, 45, 0.97, 1),
(1, '2026-04-20', 12, 64.8, 0.82, 65, 0.99, 1),
(2, '2026-04-20', 9, 56.1, 0.85, 55, 0.98, 2),
(2, '2026-04-20', 14, 71.5, 0.88, 72, 0.99, 2);

-- Insert Sample Alerts
INSERT INTO alerts (route_id, alert_type, alert_message, severity, is_resolved) VALUES
(1, 'high_crowd', 'High crowd levels expected during rush hour (18:00)', 'high', FALSE),
(2, 'weather_warning', 'Heavy rain expected, may cause delays', 'medium', FALSE),
(3, 'low_availability', 'Limited bus availability due to maintenance', 'high', TRUE),
(1, 'delay', 'Traffic congestion on main route', 'medium', FALSE);

-- Insert Sample API Logs
INSERT INTO api_logs (endpoint, method, user_id, request_data, response_status, response_time_ms) VALUES
('/api/predict', 'POST', 1, '{"hour": 8, "day_of_week": 1}', 200, 145),
('/api/predict', 'POST', 1, '{"hour": 10, "day_of_week": 1}', 200, 132),
('/api/batch-predict', 'POST', 2, '{"samples": [[8,1],[10,1]]}', 200, 234);

-- Insert Sample Analytics Summary
INSERT INTO analytics_summary (route_id, date, avg_crowd_level, peak_hour, peak_crowd_level, min_crowd_level, max_crowd_level, total_passengers) VALUES
(1, '2026-04-19', 69.4, 18, 92, 45, 92, 2750),
(2, '2026-04-19', 58.3, 14, 72, 48, 72, 1460),
(3, '2026-04-19', 88.0, 17, 98, 78, 98, 2110);
