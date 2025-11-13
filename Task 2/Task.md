# AgriPredict: AI-Driven IoT Smart Agriculture System

## Overview

**AgriPredict** is an AI-driven IoT simulation system designed to manage a smart farm. It deploys a distributed network of environmental sensors across a field, collects real-time data, and uses machine learning to predict crop yields and provide actionable insights to farmers. The system integrates edge computing for preprocessing, cloud storage for persistence, and a web/mobile dashboard for presentation.

## 1. Sensor network

The following sensors form the IoT backbone of the system, deployed across the field to create a comprehensive data collection network.

| Sensor type | Measured parameter | Purpose & rationale |
|---|---|---|
| Soil moisture sensor | Volumetric water content | Prevents over/under-watering, enables precise irrigation control, and conserves water. |
| Temperature sensor | Air & soil temperature | Monitors growing conditions critical for plant health and growth stages. |
| Humidity sensor | Ambient air humidity | Helps predict transpiration rates and disease outbreaks (e.g., fungal growth). |
| Light intensity sensor | Photosynthetically active radiation (PAR) | Measures the actual light available for photosynthesis, crucial for growth. |
| NPK sensor | Nitrogen, phosphorus, potassium (soil) | Monitors key soil macronutrients to guide precise fertilization schedules. |
| pH sensor | Soil acidity/alkalinity | Ensures soil pH is in the optimal range for the specific crop, affecting nutrient uptake. |
| Weather station | Rainfall, wind speed, wind direction, atmospheric pressure | Provides macro-environmental context for field data and weather forecasts. |
| Camera / multispectral imager | Visual & infrared imagery | Enables AI-based computer vision tasks: disease detection, pest identification, and plant counting. |
## 2. Proposed AI model for crop yield prediction

The core of AgriPredict is a machine learning model that forecasts end-of-season yield.

### Model choice: Ensemble method — Random Forest Regressor

#### Why Random Forest?

- **Handles mixed data types:** Works with numerical sensor data (temperature, moisture) and categorical data (crop type, soil type).
- **Robust to overfitting:** Averaging multiple decision trees reduces overfitting, enabling generalization across seasons and fields.
- **Feature importance:** Provides rankings of influential sensors (e.g., is sunlight more important than soil moisture for this crop?). Invaluable for farmers.
- **Non-linear relationships:** Crop growth is complex and rarely linear; Random Forests model these interactions effectively.

#### Data features for the model

- **Historical & real-time sensor data:** Time-series of all sensor readings listed above.
- **Satellite data (optional):** Normalized Difference Vegetation Index (NDVI) to assess plant health over time.
- **Management practices:** Planting date, irrigation cycles, fertilizer application.
- **Static features:** Crop type, historical yield data for the field, soil type.

#### Model workflow

1. **Data collection:** Aggregate and clean data from all sensors and sources.
2. **Feature engineering:** Create derived features like "average daily temperature," "cumulative rainfall," "days since last fertilization."
3. **Training:** Train the model on multiple seasons of historical data to learn relationships between environmental conditions, farming practices, and final yield.
4. **Prediction:** During the growing season, use real-time and forecasted data to predict yield, updating predictions as new data arrives.

## 3. Data flow diagram
## 3. Data flow diagram

The following diagram illustrates the flow of data from physical sensors to actionable insights for the farmer.

```
+-----------------+      +-----------------+      +-----------------+
|                 |      |                 |      |                 |
|   IoT Sensor    |----->|   Cloud / Edge  |----->|   Data Storage  |
|    Network      | Raw  |    Gateway      | Clean|   (Database &   |
| (In Field)      | Data |   (Preprocessing)| Data|    Data Lake)   |
|                 |      |                 |      |                 |
+-----------------+      +-----------------+      +-----------------+
                                                          |
                                                          | Structured Data
                                                          |
                                                          v
+-----------------+      +-----------------+      +-----------------+
|                 |      |                 |      |                 |
| Farmer / User   |<-----|  Web & Mobile   |<-----|   AI & Analytics |
|   Interface     |      |   Dashboard     |      |     Engine      |
| (Actions/Alerts)|Insights| (Visualization) |Predictions| (Yield Prediction |
|                 |      |                 |      |  & Analytics)   |
+-----------------+      +-----------------+      +-----------------+
                                                          ^
                                                          |
                                                          | Model Input
                                                          |
                                                  +-----------------+
                                                  |                 |
                                                  |  Training Data  |
                                                  | (Historical DB) |
                                                  |                 |
                                                  +-----------------+
```

### Diagram explanation

#### IoT Sensor Network (Physical Layer)

Sensors deployed in the field collect raw data (temperature, moisture, etc.) and transmit it wirelessly (e.g., LoRaWAN, Zigbee) to a central gateway.

#### Cloud/Edge Gateway (Collection & Preprocessing Layer)

The gateway aggregates incoming data. Edge computing can perform initial filtering, formatting, and validation to reduce bandwidth usage. Cleaned data is then sent to the cloud.

#### Data Storage (Persistence Layer)

Cleaned and structured data is stored in:
- Scalable cloud database (time-series DB for sensor data)
- Data lake for raw historical archives

#### AI & Analytics Engine (Intelligence Layer)

The system's "brain":
- Pulls structured data from storage
- Runs the trained Random Forest model to generate yield predictions and insights
- Can trigger automated rules (e.g., "if soil moisture < 25%, turn on irrigation")

#### Web & Mobile Dashboard (Presentation Layer)

Predictions, insights, and real-time sensor readings are presented to the farmer through an intuitive interface with charts, maps, and alerts.

#### Farmer/User Interface (Action Layer)

The farmer views reports, receives alerts, and takes action based on AI recommendations (manual irrigation overrides, harvest scheduling, etc.).

#### Training Data (Feedback Loop)

End-of-season actual yield data feeds back into the historical database, allowing periodic retraining and continuous model improvement.

## Conclusion

AgriPredict demonstrates a complete IoT-to-AI pipeline for precision agriculture. By combining distributed sensing, edge preprocessing, cloud analytics, and machine learning, the system enables data-driven decision-making that improves crop yields, optimizes resource use, and supports sustainable farming practices.

---

*Specification: November 2025*
``` 
