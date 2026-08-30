"""Main Streamlit dashboard for the Intelligent Freight Forecasting Model PoC."""

import streamlit as st

st.set_page_config(page_title="Intelligent Freight Forecasting Model", layout="wide")
st.title("Intelligent Freight Forecasting Model")
st.caption("SIH Internal Hackathon | Transportation & Logistics | Ministry of Steel")

st.write("This dashboard is a starter scaffold for the PoC. Add forecast, recommender, and scenario modules here.")

# Placeholder sections
st.subheader("Forecast Overview")
st.info("Freight rate forecast panel to be integrated here.")

st.subheader("Vessel Recommendation")
st.info("Recommend vessel type and port suitability logic goes here.")

st.subheader("Scenario Simulator")
st.info("Cost and idle-time scenario analysis will be added here.")
