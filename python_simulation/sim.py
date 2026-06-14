import time
import random
import csv
import os
from datetime import datetime

DATA_FILE = '../data/sensor_log.csv'

# Ensure directory exists
os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

# Create file with headers if it doesn't exist
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Timestamp', 'Temperature_C', 'Humidity', 'CO2_ppm', 'AQI', 'Status'])

def calculate_status(aqi):
    if aqi <= 50: return "Good"
    elif aqi <= 100: return "Moderate"
    elif aqi <= 150: return "Poor"
    else: return "Hazardous"

print("Starting IoT Virtual Sensor Simulation... Press Ctrl+C to stop.")
try:
    while True:
        # Generate realistic fluctuating data
        temp = round(random.uniform(22.0, 30.0), 1)
        hum = round(random.uniform(40.0, 60.0), 1)
        co2 = random.randint(400, 1200)
        aqi = int((co2 - 400) * (200 / 800)) + random.randint(0, 20) # Simulated relation
        status = calculate_status(aqi)
        
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        with open(DATA_FILE, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, temp, hum, co2, aqi, status])
            
        print(f"[{timestamp}] Data Logged | AQI: {aqi} ({status}) | Temp: {temp}°C")
        time.sleep(2) # Send data every 2 seconds
except KeyboardInterrupt:
    print("Simulation stopped.")