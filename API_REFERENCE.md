# API Reference

## Base URL
```
http://localhost:5000/api
```

## Authentication
Currently no authentication required. Production deployment should add JWT tokens.

---

## Endpoints

### 1. Health Check

#### Get System Health
**Endpoint**: `GET /health`

**Description**: Check system status, model availability, and database connectivity

**Response**:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "database_connected": true,
  "timestamp": "2026-04-20 10:30:45.123456"
}
```

**Status Codes**: `200 OK`

---

### 2. Predictions

#### Single Prediction
**Endpoint**: `POST /predict`

**Description**: Get crowd level prediction for specific parameters

**Request Body**:
```json
{
  "hour": 8,
  "day_of_week": 1,
  "day_of_month": 20,
  "weather_condition": "sunny",
  "temperature": 25.5,
  "route_id": 1
}
```

**Response** (Success):
```json
{
  "prediction": 82.45,
  "input_features": { ... },
  "status": "success"
}
```

**Response** (Error):
```json
{
  "error": "Model not loaded"
}
```

**Status Codes**: 
- `200 OK` - Prediction successful
- `400 Bad Request` - Invalid input
- `503 Service Unavailable` - Model not loaded

**Required Fields**:
- `hour` (integer 0-23)
- `day_of_week` (integer 0-6)
- `day_of_month` (integer 1-31)
- `weather_condition` (string: "sunny", "cloudy", "rainy", "snowy")
- `temperature` (float, °C)
- `route_id` (integer)

**Example**:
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

---

#### Batch Predictions
**Endpoint**: `POST /batch-predict`

**Description**: Get predictions for multiple samples

**Request Body**:
```json
{
  "samples": [
    [8, 1, 20, "sunny", 25, 1],
    [10, 1, 20, "sunny", 26, 1],
    [12, 1, 20, "cloudy", 24, 2]
  ]
}
```

**Response**:
```json
{
  "predictions": [82.45, 45.32, 63.21],
  "count": 3,
  "status": "success"
}
```

**Status Codes**: 
- `200 OK` - Predictions successful
- `400 Bad Request` - Invalid input
- `503 Service Unavailable` - Model not loaded

---

### 3. Routes

#### Get All Routes
**Endpoint**: `GET /routes`

**Description**: List all available bus routes

**Response**:
```json
{
  "routes": [
    {
      "route_id": 1,
      "route_name": "Route 1",
      "start_location": "Central Station",
      "end_location": "Airport Terminal",
      "total_stops": 25,
      "route_type": "express",
      "average_duration": 45.5
    },
    {
      "route_id": 2,
      "route_name": "Route 2",
      "start_location": "Downtown Plaza",
      "end_location": "Shopping Mall",
      "total_stops": 15,
      "route_type": "local",
      "average_duration": 35.0
    }
  ],
  "count": 2,
  "status": "success"
}
```

**Status Codes**: `200 OK`, `503 Service Unavailable`

**Example**:
```bash
curl -X GET http://localhost:5000/api/routes
```

---

#### Get Route Details
**Endpoint**: `GET /route/<route_id>`

**Description**: Get detailed information for a specific route

**Path Parameters**:
- `route_id` (integer): The route identifier

**Response**:
```json
{
  "route": {
    "route_id": 1,
    "route_name": "Route 1",
    "start_location": "Central Station",
    "end_location": "Airport Terminal",
    "total_stops": 25,
    "route_type": "express",
    "average_duration": 45.5,
    "created_at": "2026-04-15 10:00:00",
    "updated_at": "2026-04-15 10:00:00"
  },
  "status": "success"
}
```

**Status Codes**: 
- `200 OK` - Route found
- `404 Not Found` - Route does not exist
- `503 Service Unavailable` - Database unavailable

**Example**:
```bash
curl -X GET http://localhost:5000/api/route/1
```

---

### 4. Historical Data

#### Get Historical Crowd Data
**Endpoint**: `GET /historical/<route_id>`

**Description**: Get historical crowd data for a specific route

**Path Parameters**:
- `route_id` (integer): The route identifier

**Query Parameters**:
- `days` (integer, optional): Number of days to retrieve (default: 7, max: 365)

**Response**:
```json
{
  "route_id": 1,
  "data": [
    {
      "data_id": 1,
      "route_id": 1,
      "date": "2026-04-19",
      "hour": 8,
      "day_of_week": 0,
      "crowd_level": 85,
      "capacity": 100,
      "occupancy_rate": 0.85,
      "weather_condition": "sunny",
      "temperature": 22.5,
      "humidity": 65.0,
      "wind_speed": 5.2,
      "precipitation": 0.0
    }
  ],
  "count": 42,
  "status": "success"
}
```

**Status Codes**: 
- `200 OK` - Data retrieved
- `400 Bad Request` - Invalid parameters
- `503 Service Unavailable` - Database unavailable

**Example**:
```bash
# Get last 7 days
curl -X GET http://localhost:5000/api/historical/1

# Get last 14 days
curl -X GET "http://localhost:5000/api/historical/1?days=14"

# Get last 30 days
curl -X GET "http://localhost:5000/api/historical/1?days=30"
```

---

### 5. Analytics

#### Get Analytics Summary
**Endpoint**: `GET /analytics`

**Description**: Get overall analytics including route performance and active alerts

**Response**:
```json
{
  "route_performance": [
    {
      "route_id": 1,
      "route_name": "Route 1",
      "avg_crowd": 65.4,
      "days_tracked": 30,
      "avg_prediction_accuracy": 0.87
    }
  ],
  "active_alerts": [
    {
      "alert_id": 5,
      "route_id": 1,
      "route_name": "Route 1",
      "alert_type": "high_crowd",
      "alert_message": "High crowd levels expected during rush hour (18:00)",
      "severity": "high",
      "created_at": "2026-04-20 09:00:00"
    }
  ],
  "status": "success"
}
```

**Status Codes**: `200 OK`, `503 Service Unavailable`

**Example**:
```bash
curl -X GET http://localhost:5000/api/analytics
```

---

### 6. Alerts

#### Get Active Alerts
**Endpoint**: `GET /alerts/active`

**Description**: Get all currently active alerts

**Response**:
```json
{
  "alerts": [
    {
      "alert_id": 5,
      "route_id": 1,
      "route_name": "Route 1",
      "alert_type": "high_crowd",
      "alert_message": "High crowd levels expected during rush hour (18:00)",
      "severity": "high",
      "is_resolved": false,
      "created_at": "2026-04-20 09:00:00",
      "resolved_at": null
    },
    {
      "alert_id": 6,
      "route_id": 2,
      "route_name": "Route 2",
      "alert_type": "weather_warning",
      "alert_message": "Heavy rain expected, may cause delays",
      "severity": "medium",
      "is_resolved": false,
      "created_at": "2026-04-20 08:30:00",
      "resolved_at": null
    }
  ],
  "count": 2,
  "status": "success"
}
```

**Status Codes**: `200 OK`, `503 Service Unavailable`

**Alert Types**:
- `high_crowd` - Unusually high passenger levels
- `low_availability` - Limited bus availability
- `weather_warning` - Adverse weather conditions
- `delay` - Traffic or operational delays

**Severity Levels**:
- `low` - Minor issue
- `medium` - Moderate issue
- `high` - Significant issue
- `critical` - Emergency situation

**Example**:
```bash
curl -X GET http://localhost:5000/api/alerts/active
```

---

## Error Handling

### Common Error Responses

#### 400 Bad Request
```json
{
  "error": "No data provided"
}
```

#### 404 Not Found
```json
{
  "error": "Route not found"
}
```

#### 503 Service Unavailable
```json
{
  "error": "Model not loaded"
}
```

#### 500 Internal Server Error
```json
{
  "error": "Internal server error"
}
```

---

## Request/Response Specifications

### Header Requirements
```
Content-Type: application/json
Accept: application/json
```

### Data Types

| Type | Format | Example |
|------|--------|---------|
| integer | whole number | `8`, `25` |
| float | decimal number | `22.5`, `65.4` |
| string | text | `"sunny"`, `"Route 1"` |
| boolean | true/false | `true`, `false` |
| date | YYYY-MM-DD | `"2026-04-20"` |
| datetime | YYYY-MM-DD HH:MM:SS | `"2026-04-20 10:30:45"` |

---

## Rate Limiting (Future)

Currently no rate limiting is implemented. In production:
- Recommendations: 100 requests/minute per IP
- Burst: 20 requests

```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 99
X-RateLimit-Reset: 1618881045
```

---

## Pagination (Future)

For endpoints returning large datasets:
```
GET /historical/1?page=2&limit=50

{
  "data": [...],
  "pagination": {
    "page": 2,
    "limit": 50,
    "total": 245,
    "pages": 5
  }
}
```

---

## API Testing Tools

### Postman Collection
Import into Postman for easy API testing:
```json
{
  "info": {
    "name": "Bus Crowd API",
    "version": "1.0"
  },
  "request": [
    {
      "name": "Single Prediction",
      "request": {
        "method": "POST",
        "url": "http://localhost:5000/api/predict"
      }
    }
  ]
}
```

### CURL Examples

**Get Health Status**:
```bash
curl http://localhost:5000/api/health
```

**Make Prediction**:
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

**Get Routes**:
```bash
curl http://localhost:5000/api/routes | jq
```

---

## WebSocket Support (Future)

For real-time updates:
```javascript
const ws = new WebSocket("ws://localhost:5000/ws");

ws.onmessage = function(event) {
  const data = JSON.parse(event.data);
  console.log("Real-time update:", data);
};
```

---

## API Versioning (Future)

```
GET /api/v1/predict
GET /api/v2/predict (with enhanced features)
```

---

## Changelog

### Version 1.0 (Current)
- Single and batch predictions
- Route information retrieval
- Historical data access
- Analytics dashboard
- Alert management
- Health check endpoint

### Planned Features
- Authentication & authorization
- Rate limiting
- WebSocket support
- API versioning
- Caching layer
- Response compression
