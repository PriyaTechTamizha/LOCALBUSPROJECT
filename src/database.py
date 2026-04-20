"""
Database Connection Module
Handles database connections and operations for the Bus Crowd Prediction System
"""
import mysql.connector
from mysql.connector import Error
from contextlib import contextmanager
import logging

logger = logging.getLogger(__name__)


class DatabaseConnection:
    """Manages MySQL database connections"""

    def __init__(self, host="localhost", user="root", password="", database="bus_crowd_prediction"):
        """Initialize database connection parameters"""
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                logger.info("Database connection established successfully")
                return True
        except Error as e:
            logger.error(f"Error while connecting to database: {e}")
            return False

    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            logger.info("Database connection closed")

    @contextmanager
    def get_cursor(self):
        """Context manager for database cursor"""
        cursor = self.connection.cursor(dictionary=True)
        try:
            yield cursor
            self.connection.commit()
        except Error as e:
            self.connection.rollback()
            logger.error(f"Database error: {e}")
            raise
        finally:
            cursor.close()

    def execute_query(self, query, params=None):
        """Execute a SELECT query"""
        try:
            with self.get_cursor() as cursor:
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                return cursor.fetchall()
        except Error as e:
            logger.error(f"Query execution error: {e}")
            return None

    def execute_update(self, query, params=None):
        """Execute INSERT, UPDATE, or DELETE query"""
        try:
            with self.get_cursor() as cursor:
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                return cursor.rowcount
        except Error as e:
            logger.error(f"Update execution error: {e}")
            return None

    def insert_crowd_data(self, route_id, date, hour, day_of_week, crowd_level, 
                         capacity, weather_condition, temperature):
        """Insert crowd data record"""
        query = """
        INSERT INTO crowd_data 
        (route_id, date, hour, day_of_week, crowd_level, capacity, 
         occupancy_rate, weather_condition, temperature)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        occupancy_rate = crowd_level / capacity if capacity > 0 else 0
        params = (route_id, date, hour, day_of_week, crowd_level, capacity, 
                 occupancy_rate, weather_condition, temperature)
        return self.execute_update(query, params)

    def insert_prediction(self, route_id, prediction_date, prediction_hour, 
                         predicted_level, confidence, user_id):
        """Insert prediction record"""
        query = """
        INSERT INTO predictions 
        (route_id, prediction_date, prediction_hour, predicted_crowd_level, 
         confidence_score, user_id)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (route_id, prediction_date, prediction_hour, predicted_level, 
                 confidence, user_id)
        return self.execute_update(query, params)

    def get_crowd_data(self, route_id=None, days=7):
        """Retrieve crowd data for analysis"""
        if route_id:
            query = """
            SELECT * FROM crowd_data 
            WHERE route_id = %s AND date >= DATE_SUB(CURDATE(), INTERVAL %s DAY)
            ORDER BY date DESC, hour
            """
            return self.execute_query(query, (route_id, days))
        else:
            query = """
            SELECT * FROM crowd_data 
            WHERE date >= DATE_SUB(CURDATE(), INTERVAL %s DAY)
            ORDER BY route_id, date DESC, hour
            """
            return self.execute_query(query, (days,))

    def get_route_info(self, route_id):
        """Get information about a specific route"""
        query = "SELECT * FROM bus_routes WHERE route_id = %s"
        result = self.execute_query(query, (route_id,))
        return result[0] if result else None

    def get_all_routes(self):
        """Get all bus routes"""
        query = "SELECT * FROM bus_routes ORDER BY route_id"
        return self.execute_query(query)

    def log_api_call(self, endpoint, method, user_id, request_data, response_status, response_time):
        """Log API call to database"""
        query = """
        INSERT INTO api_logs (endpoint, method, user_id, request_data, response_status, response_time_ms)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (endpoint, method, user_id, request_data, response_status, response_time)
        return self.execute_update(query, params)

    def get_route_performance(self):
        """Get route performance summary"""
        query = "SELECT * FROM route_performance"
        return self.execute_query(query)

    def get_active_alerts(self):
        """Get active alerts"""
        query = """
        SELECT a.*, r.route_name FROM alerts a 
        JOIN bus_routes r ON a.route_id = r.route_id 
        WHERE a.is_resolved = FALSE
        """
        return self.execute_query(query)


if __name__ == "__main__":
    # Test database connection
    db = DatabaseConnection()
    if db.connect():
        routes = db.get_all_routes()
        print("Available routes:", routes)
        db.disconnect()
