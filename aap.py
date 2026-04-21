import streamlit as st
from PIL import Image
import numpy as np

st.set_page_config(layout="wide")

st.title("Solar Roof Estimator")

uploaded_file = st.file_uploader("Upload Google Maps Screenshot", type=["png","jpg","jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    st.sidebar.header("Inputs")

    known_distance = st.sidebar.number_input("Known distance (m)", value=10.0)
    panel_power = st.sidebar.number_input("Panel power (W)", value=450.0)
    panel_area = st.sidebar.number_input("Panel area (m²)", value=1.95)
    cost_per_kw = st.sidebar.number_input("£ per kWp", value=900)

    st.write("⚠️ This is a simplified cloud version.")
    st.write("Use desktop version for full drawing + editing.")

    if st.button("Estimate"):
        # Simple placeholder calculation
        area = 100  # dummy until drawing is added
        panels = int(area / panel_area)
        kwp = panels * panel_power / 1000
        cost = kwp * cost_per_kw

        st.success(f"Panels: {panels}")
        st.success(f"System size: {kwp:.1f} kWp")
        st.success(f"Estimated cost: £{cost:,.0f}")  
