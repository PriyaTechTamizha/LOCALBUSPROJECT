/**
 * Main Application Logic
 */

// DOM Elements
const predictionForm = document.getElementById("predictionForm");
const resultContainer = document.getElementById("resultContainer");
const resultValue = document.getElementById("resultValue");
const confidenceScore = document.getElementById("confidenceScore");
const crowdLevelBar = document.getElementById("crowdLevelBar");

/**
 * Initialize the application
 */
function init() {
    console.log("Initializing application...");
    
    // Set up event listeners
    predictionForm.addEventListener("submit", handlePredictionSubmit);
    
    // Load initial data
    loadAnalytics();
    
    // Check API health
    checkAPIHealth();
}

/**
 * Handle prediction form submission
 */
async function handlePredictionSubmit(event) {
    event.preventDefault();
    
    try {
        // Collect form data
        const features = {
            hour: parseInt(document.getElementById("hour").value),
            day_of_week: parseInt(document.getElementById("dayOfWeek").value),
            day_of_month: parseInt(document.getElementById("dayOfMonth").value),
            weather_condition: document.getElementById("weather").value,
            temperature: parseFloat(document.getElementById("temperature").value),
            route_id: parseInt(document.getElementById("routeId").value)
        };
        
        console.log("Submitting prediction with features:", features);
        
        // Show loading state
        predictionForm.classList.add("loading");
        
        // Make API call
        const response = await APIService.predictCrowd(features);
        
        // Remove loading state
        predictionForm.classList.remove("loading");
        
        if (response.status === "success") {
            displayPredictionResult(response.prediction);
        } else {
            showAlert("Prediction failed. Please try again.", "error");
        }
    } catch (error) {
        console.error("Prediction error:", error);
        predictionForm.classList.remove("loading");
        showAlert("An error occurred during prediction. Please check your connection.", "error");
    }
}

/**
 * Display prediction result
 */
function displayPredictionResult(prediction) {
    // Normalize prediction to 0-100 scale
    const normalizedPrediction = Math.min(Math.max(prediction, 0), 100);
    
    // Update result display
    resultValue.textContent = normalizedPrediction.toFixed(2) + " %";
    confidenceScore.textContent = "85%"; // Placeholder
    
    // Update crowd level bar
    crowdLevelBar.style.width = normalizedPrediction + "%";
    
    // Show result container
    resultContainer.style.display = "block";
    
    // Scroll to result
    resultContainer.scrollIntoView({ behavior: "smooth" });
    
    console.log("Prediction displayed:", normalizedPrediction);
}

/**
 * Load analytics data
 */
async function loadAnalytics() {
    try {
        const data = await APIService.getAnalytics();
        
        if (data.status === "success") {
            updateAnalytics(data);
        }
    } catch (error) {
        console.warn("Could not load analytics:", error);
    }
}

/**
 * Update analytics display
 */
function updateAnalytics(data) {
    // Update average crowd level
    const avgCrowdElement = document.getElementById("avgCrowd");
    if (avgCrowdElement && data.average_crowd) {
        avgCrowdElement.textContent = data.average_crowd.toFixed(2) + " %";
    }
    
    // Update peak hours
    const peakHoursElement = document.getElementById("peakHours");
    if (peakHoursElement && data.peak_hours) {
        peakHoursElement.textContent = data.peak_hours.join(", ");
    }
    
    console.log("Analytics updated");
}

/**
 * Check API health
 */
async function checkAPIHealth() {
    try {
        const health = await APIService.getHealth();
        console.log("API Health:", health);
        
        if (health.model_loaded === false) {
            showAlert("Warning: ML model not loaded. Predictions may not be available.", "info");
        }
    } catch (error) {
        console.warn("API health check failed:", error);
        showAlert("Cannot connect to backend. Some features may not work.", "error");
    }
}

/**
 * Show alert message
 */
function showAlert(message, type = "info") {
    const alertDiv = document.createElement("div");
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;
    
    const container = document.querySelector(".container");
    container.insertBefore(alertDiv, container.firstChild);
    
    // Auto-remove alert after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

/**
 * Scroll to prediction section
 */
function scrollToPredict() {
    const predictSection = document.getElementById("predict");
    predictSection.scrollIntoView({ behavior: "smooth" });
}

/**
 * Format prediction value
 */
function formatPrediction(value) {
    return Math.round(value * 100) / 100;
}

/**
 * Get day name from day of week number
 */
function getDayName(dayOfWeek) {
    const days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
    return days[dayOfWeek] || "Unknown";
}

/**
 * Get weather emoji
 */
function getWeatherEmoji(weather) {
    const weatherEmojis = {
        "sunny": "☀️",
        "cloudy": "☁️",
        "rainy": "🌧️",
        "snowy": "❄️"
    };
    return weatherEmojis[weather] || "🌡️";
}

// Initialize when DOM is ready
if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
} else {
    init();
}
