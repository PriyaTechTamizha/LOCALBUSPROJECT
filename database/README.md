-- Database Connection and Configuration Guide

-- Connection Parameters:
-- Host: localhost (or your database server IP)
-- Port: 3306 (default MySQL port)
-- Database: bus_crowd_prediction
-- User: root (or your MySQL user)
-- Password: (your MySQL password)

-- Setup Instructions:

-- 1. Create the database and tables:
--    mysql -u root -p < schema.sql

-- 2. Insert sample data:
--    mysql -u root -p bus_crowd_prediction < sample_data.sql

-- 3. Verify installation:
--    mysql -u root -p bus_crowd_prediction
--    SHOW TABLES;
--    SELECT COUNT(*) FROM users;

-- Create Database User for Application:
-- CREATE USER 'bus_app'@'localhost' IDENTIFIED BY 'secure_password';
-- GRANT ALL PRIVILEGES ON bus_crowd_prediction.* TO 'bus_app'@'localhost';
-- FLUSH PRIVILEGES;

-- Useful Queries:

-- Get total records in each table
SELECT 'users' as table_name, COUNT(*) as record_count FROM users
UNION ALL
SELECT 'bus_routes', COUNT(*) FROM bus_routes
UNION ALL
SELECT 'crowd_data', COUNT(*) FROM crowd_data
UNION ALL
SELECT 'predictions', COUNT(*) FROM predictions
UNION ALL
SELECT 'alerts', COUNT(*) FROM alerts;

-- Get average crowd level by route
SELECT route_id, AVG(crowd_level) as avg_crowd FROM crowd_data GROUP BY route_id;

-- Get model performance summary
SELECT model_name, MAX(training_date) as latest_training, accuracy, mae, rmse FROM model_performance GROUP BY model_name;

-- Get prediction accuracy
SELECT AVG(accuracy) as avg_accuracy FROM predictions WHERE created_at >= DATE_SUB(NOW(), INTERVAL 7 DAY);

-- Get active alerts
SELECT a.route_id, r.route_name, a.alert_type, a.alert_message, a.severity 
FROM alerts a 
JOIN bus_routes r ON a.route_id = r.route_id 
WHERE a.is_resolved = FALSE;

-- Database Maintenance:

-- Backup database:
-- mysqldump -u root -p bus_crowd_prediction > backup.sql

-- Restore database:
-- mysql -u root -p bus_crowd_prediction < backup.sql

-- Check database size:
-- SELECT 
--   ROUND(SUM(data_length+index_length)/1024/1024, 2) as size_mb 
-- FROM information_schema.tables 
-- WHERE table_schema = 'bus_crowd_prediction';

-- Optimize tables:
-- OPTIMIZE TABLE users, bus_routes, crowd_data, predictions, alerts;

-- Check for slow queries:
-- SET GLOBAL slow_query_log = 'ON';
-- SET GLOBAL long_query_time = 2;
