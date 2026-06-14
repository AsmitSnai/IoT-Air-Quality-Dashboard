import streamlit as st
import pandas as pd
import plotly.express as px
import time

# --- PAGE CONFIG ---
st.set_page_config(page_title="Air Quality IoT Dashboard", layout="wide")

# --- UI/UX Sophisticated Soft & Light Styling ---
st.markdown("""
    <style>
    .stApp {
        background-color: #FAFCFC;
    }
    .metric-card {
        background-color: #FFFFFF;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.03);
        border: 1px solid #E8F0F2;
        text-align: center;
    }
    h1, h2, h3, p {
        color: #4A5568 !important;
        font-family: 'Helvetica Neue', sans-serif;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🌿 IoT-Based Air Quality Monitoring Dashboard")
st.write("Real-time environmental telemetry and pollution tracking.")

DATA_FILE = '../data/sensor_log.csv'

def load_data():
    try:
        # If GPU is enabled and data is massive, one could use cuDF here:
        # import cudf; df = cudf.read_csv(DATA_FILE).to_pandas()
        df = pd.read_csv(DATA_FILE)
        return df.tail(50) # Get last 50 readings
    except Exception as e:
        return pd.DataFrame()

placeholder = st.empty()

while True:
    df = load_data()
    
    if not df.empty:
        latest = df.iloc[-1]
        
        with placeholder.container():
            # Metrics Row
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"<div class='metric-card'><h3>AQI Level</h3><h2 style='color:#718096;'>{latest['AQI']}</h2></div>", unsafe_allow_html=True)
            with col2:
                st.markdown(f"<div class='metric-card'><h3>Status</h3><h2 style='color:{'#68D391' if latest['Status']=='Good' else '#FC8181'};'>{latest['Status']}</h2></div>", unsafe_allow_html=True)
            with col3:
                st.markdown(f"<div class='metric-card'><h3>CO₂ (ppm)</h3><h2 style='color:#718096;'>{latest['CO2_ppm']}</h2></div>", unsafe_allow_html=True)
            with col4:
                st.markdown(f"<div class='metric-card'><h3>Temp (°C)</h3><h2 style='color:#718096;'>{latest['Temperature_C']}</h2></div>", unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Charts
            col_chart1, col_chart2 = st.columns(2)
            
            with col_chart1:
                fig_aqi = px.line(df, x='Timestamp', y='AQI', title='Real-time Air Quality Index',
                                  color_discrete_sequence=['#A0AEC0'])
                fig_aqi.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig_aqi, use_container_width=True)
                
            with col_chart2:
                fig_co2 = px.area(df, x='Timestamp', y='CO2_ppm', title='CO₂ Concentration Levels',
                                  color_discrete_sequence=['#B2F5EA'])
                fig_co2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig_co2, use_container_width=True)
                
            # Alerts
            if latest['AQI'] > 100:
                st.error(f"⚠️ ALERT: Air quality is {latest['Status']}. Immediate action recommended.")
            else:
                st.success("✅ Environment is safe.")
    else:
        st.warning("Awaiting sensor data... Run the simulation script.")
        
    time.sleep(2)