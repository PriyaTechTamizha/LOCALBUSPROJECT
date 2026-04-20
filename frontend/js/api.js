/**
 * API Service Module
 * Handles all API calls to the backend
 */

const API_BASE_URL = "http://localhost:5000/api";

class APIService {
    /**
     * Make a GET request
     */
    static async get(endpoint) {
        try {
            const response = await fetch(`${API_BASE_URL}${endpoint}`, {
                method: "GET",
                headers: {
                    "Content-Type": "application/json",
                }
            });
            return await response.json();
        } catch (error) {
            console.error("GET request error:", error);
            throw error;
        }
    }

    /**
     * Make a POST request
     */
    static async post(endpoint, data) {
        try {
            const response = await fetch(`${API_BASE_URL}${endpoint}`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify(data)
            });
            return await response.json();
        } catch (error) {
            console.error("POST request error:", error);
            throw error;
        }
    }

    /**
     * Predict crowd level
     */
    static async predictCrowd(features) {
        return this.post("/predict", features);
    }

    /**
     * Batch predictions
     */
    static async batchPredict(samples) {
        return this.post("/batch-predict", { samples: samples });
    }

    /**
     * Get health status
     */
    static async getHealth() {
        return this.get("/health");
    }

    /**
     * Get analytics data
     */
    static async getAnalytics() {
        return this.get("/analytics");
    }

    /**
     * Get historical data
     */
    static async getHistoricalData(routeId = null, days = 7) {
        let endpoint = `/historical?days=${days}`;
        if (routeId) {
            endpoint += `&route_id=${routeId}`;
        }
        return this.get(endpoint);
    }
}

// Export for use in other modules
if (typeof module !== 'undefined' && module.exports) {
    module.exports = APIService;
}
