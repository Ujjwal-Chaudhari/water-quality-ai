import streamlit as st

st.title("💧 AI-Based Water Quality Prediction System")

ph = st.slider("Enter pH value", 0.0, 14.0, 7.0)
turbidity = st.slider("Enter Turbidity (NTU)", 0.0, 10.0, 1.0)
source = st.selectbox("Water Source", ["Tap", "Well", "River", "Lake", "Borewell"])

if ph < 6.5 or ph > 8.5 or turbidity > 5:
    st.error("❌ Unsafe Water\nHigh Risk\nPossible bacterial contamination")
elif turbidity > 2:
    st.warning("⚠️ Moderate Quality\nUse after boiling or filtration")
else:
    st.success("✅ Safe Water\nSuitable for drinking")

st.caption("Community Engagement Project | AI-Based Water Quality Prediction")

