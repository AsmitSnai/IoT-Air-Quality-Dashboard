# 🌿 IoT-Based Air Quality & Pollution Monitoring Dashboard

## 📌 Overview
An industry-grade IoT solution designed to monitor environmental parameters (AQI, CO₂, Temperature, Humidity) in real-time. This project features both a hardware implementation strategy and a complete virtual simulation powering a visually sophisticated Streamlit dashboard.

## 🎯 Problem Statement
Poor indoor and ambient air quality severely impacts human health. Traditional monitoring systems lack real-time localized tracking and proactive alerting mechanisms. This project provides a continuous, automated monitoring layer to ensure environmental safety.

## ⚙️ Tech Stack & Components
* **Hardware (Optional):** ESP32, MQ135 Gas Sensor, DHT22 Temperature Sensor.
* **Software Simulation:** Python, Pandas.
* **Dashboard UI:** Streamlit, Plotly.

## 🚀 Setup & Execution
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the simulation: `python python_simulation/sim.py`
4. Launch the dashboard: `streamlit run dashboard/app.py`

## 📊 Features
- Live Data Telemetry (Simulated or Serial).
- Automated AQI Calculation & Categorization.
- Threshold-based Visual Alerting.
- Downloadable CSV Reports.
- Breathtaking, soft-themed UI/UX.

## 🔮 Future Improvements
- Integrate Machine Learning (utilizing GPU via cuDF/XGBoost) for predictive AQI forecasting.
- Implement hardware MQTT protocols.