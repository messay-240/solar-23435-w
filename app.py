import streamlit as st

# Page setup
st.set_page_config(page_title="Solar Energy Estimator", page_icon="☀️")

st.title("☀️ Solar Energy Production Calculator")
st.markdown("""
### ICT in Renewable Energy
Information Technology helps us predict energy yields. This tool uses the standard formula:
**E = A * r * H * PR**
*   **E**: Energy (kWh)
*   **A**: Total solar panel area (m²)
*   **r**: Solar panel yield or efficiency (%)
*   **H**: Annual average solar radiation on tilted panels (shadeless)
*   **PR**: Performance ratio (coefficient for losses)
""")

# Sidebar Inputs
st.sidebar.header("Input Parameters")
area = st.sidebar.number_input("Total Panel Area (m²)", min_value=1.0, value=10.0, step=1.0)
efficiency = st.sidebar.slider("Panel Efficiency (%)", min_value=5, max_value=25, value=18)
sun_hours = st.sidebar.slider("Daily Sun Hours (Average)", min_value=1.0, max_value=12.0, value=5.0)

# Performance Ratio (Losses due to heat, cables, inverter etc.)
# Usually between 0.5 and 0.9, default is 0.75
pr = 0.75 

# Calculation
# Energy (kWh) = Area (m2) * Efficiency (%) * Sun Hours (h) * Performance Ratio
daily_energy = area * (efficiency / 100) * sun_hours * pr

st.divider()

# Display Results
col1, col2 = st.columns(2)

with col1:
    st.metric(label="Daily Energy Output", value=f"{daily_energy:.2f} kWh")
    st.metric(label="Monthly Estimate", value=f"{daily_energy * 30:.2f} kWh")

with col2:
    # Calculating how many LED bulbs (10W) this could power for 5 hours
    bulbs = (daily_energy * 1000) / (10 * 5)
    st.metric(label="Powers 10W LED Bulbs", value=int(bulbs))
    
    # CO2 Savings (Approx 0.4kg per kWh)
    co2 = daily_energy * 0.4
    st.metric(label="Daily CO2 Saved", value=f"{co2:.2f} kg")

# Visual Data Representation
st.subheader("System Summary")
data = {
    "Parameter": ["Area", "Efficiency", "Sun Hours", "System Losses (PR)"],
    "Value": [f"{area} m²", f"{efficiency}%", f"{sun_hours} hrs", f"{(1-pr)*100}%"]
}
st.table(data)

st.success("✅ This simulation helps in the initial ICT phase of 'Site Assessment' for Renewable Energy projects.")
