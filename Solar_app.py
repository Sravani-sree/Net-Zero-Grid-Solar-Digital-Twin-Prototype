import streamlit as st
import pandas as pd

# Set page configuration for a modern feel
st.set_page_config(page_title="Net-Zero Solar Predictive Maintenance", layout="wide")

# ==========================================
# CUSTOM CSS FOR STYLING (HACKY BUT NECESSARY)
# ==========================================
st.markdown("""
<style>
    /* Styling for output headers */
    .classification-label {
        font-weight: bold;
        font-size: 1.2rem;
        padding: 5px;
        border-radius: 5px;
        color: white;
    }
    /* Styling for Action and Goal labels */
    .action-header { font-weight: bold; color: #4F8BF9; margin-top: 10px;}
    .goal-header { font-weight: bold; color: #2E7D32; margin-top: 10px;}
</style>
""", unsafe_allow_html=True)

# ==========================================
# APP LAYOUT & TEXT (BASED ON FIGURES)
# ==========================================

st.title("☀️ Net-Zero Grid: Solar Digital Twin Prototype")
st.markdown("""
### Physically-Informed Predictive Maintenance Architecture
This dashboard simulates the real-time operation of the Digital Twin. Use the sliders on the left (inputs) to view the classification, action, and impact on the right (outputs), matching the methodology of Figure 2.
---
""")

# ==========================================
# PROTOTYPE MODEL LOGIC (FIGURE 2 REPLICATION)
# ==========================================
def run_classification_sim(irradiation, ambient_temp, module_temp):
    """
    This simulates the logic inside the XGBoost Digital Twin.
    In a real app, this function would call `model.predict(input_data)`.
    """
    
    # ------------------------------------------------
    # Heuristic Logic simulating the model outputs
    # ------------------------------------------------
    
    # Check for nighttime/offline (VERY low irradiation)
    if irradiation < 50:
        return {
            "id": 4, "name": "RED", "desc": "OFFLINE (OT/Night)", "color": "#d32f2f", # Dark Red
            "action": "Grid Isolation", "goal": "Ensuring Grid Stability"
        }

    # Check for severe fault/overheating (high Module Temp despite lower ambient)
    elif module_temp > (ambient_temp + 45):
        return {
            "id": 3, "name": "ORANGE", "desc": "REPAIR (Hardware/Inverter Fault)", "color": "#f57c00", # Orange
            "action": "Deploy Technician", "goal": "Minimizing Carbon Leakage"
        }
    
    # Check for maintenance/soiling (High irradiation, average ambient, lower module temp than expected due to dirt insulation)
    elif irradiation > 700 and module_temp < (ambient_temp + 15):
        return {
            "id": 2, "name": "YELLOW", "desc": "MAINTENANCE (Soiling/Dust)", "color": "#fbc02d", # Darker Yellow for contrast
            "action": "Trigger Panel Cleaning", "goal": "OPEX Optimization"
        }
    
    # Otherwise, it's Optimal Performance
    else:
        return {
            "id": 1, "name": "GREEN", "desc": "OPTIMAL (Daytime)", "color": "#2e7d32", # Dark Green
            "action": "Max Green Grid Injection", "goal": "Maximized Carbon Offsets"
        }

# ==========================================
# INPUT SLIDERS (SIDEBAR)
# ==========================================
st.sidebar.header("Input Sensor Data")
st.sidebar.markdown("---")

# Use sliders to define values based on typical meteorological/technical ranges
irrad_input = st.sidebar.slider(
    "1. IRRADIATION Sensor (W/m²)", 
    min_value=0, max_value=1200, value=800, step=10, 
    help="Current sunlight intensity."
)

amb_temp_input = st.sidebar.slider(
    "2. AMBIENT TEMP. Sensor (°C)", 
    min_value=-10, max_value=50, value=25, step=1,
    help="Outside air temperature."
)

# Crucial for physical inference logic
mod_temp_input = st.sidebar.slider(
    "3. MODULE TEMP. Sensor (°C)", 
    min_value=-10, max_value=85, value=45, step=1,
    help="Surface temperature of the panels."
)

# Run simulation based on inputs
classification_result = run_classification_sim(irrad_input, amb_temp_input, mod_temp_input)


# ==========================================
# DIGITAL TWIN OUTPUT (MAIN PANEL)
# ==========================================

# Using Columns to match the layout flow of Figure 2
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("---")
    # mimicking the middle blue box
    st.success("XGBOOST DIGITAL TWIN Classifier (Prototype Ready)")
    st.info("TRL 5: Technology Validated")
    st.write(f"**Current Input State:** {irrad_input} W/m², {amb_temp_input}°C Amb, {mod_temp_input}°C Mod.")
    st.markdown("---")

with col2:
    # Display the Net-Zero Goals marker
    st.markdown("<p style='text-align: right; color: #757575;'>Academic Net-Zero 2070</p>", unsafe_allow_html=True)
    
# Displaying the results clearly
st.subheader("Simulated Output")

# 1. Classification Box (mimics the color coding)
st.markdown(f"**Digital Twin Classification:**")
st.markdown(
    f"<div class='classification-label' style='background-color: {classification_result['color']};'>"
    f"Class {classification_result['id']}. {classification_result['name']}: {classification_result['desc']}"
    f"</div>", 
    unsafe_allow_html=True
)

st.markdown("---")

# 2. Results Flow
r_col1, r_col2 = st.columns(2)

with r_col1:
    st.markdown("<div class='action-header'>⬇️ REQUIRED PHYSICAL ACTION ⬇️</div>", unsafe_allow_html=True)
    st.code(classification_result['action'], language='bash') # Display as code for 'command' look

with r_col2:
    st.markdown("<div class='goal-header'>⬆️ NET-ZERO GOAL IMPACT ⬆️</div>", unsafe_allow_html=True)
    st.success(classification_result['goal'])


# ==========================================
# ADDING METHODOLOGY REFERENCE (OPTIONAL)
# ==========================================
st.sidebar.markdown("---")
st.sidebar.subheader("System Architecture")
with st.sidebar.expander("Show Methodology (Fig 1&2)", expanded=False):
    st.markdown("""
    **Methodology Overview:**
    This app replicates the real-time classification pipeline derived from:
    * **Data:** Optimized from Kaggle Plants 1 & 2.
    * **Model:** XGBoost Classifier.
    * **Logic:** Physically-Informed. Instead of purely black-box statistical correlation, the Digital Twin understands expected operating parameters (e.g., Module temperature should usually ambient air temperature + dynamic sun heating). Deviation outside expected physical limits signals a fault (Soiling, Hardware Fault).
    """)