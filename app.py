import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="HealthShield AI", layout="wide")

# ======================
# HEADER
# ======================

st.markdown("""
<style>
.big-title {
    font-size:40px;
    font-weight:bold;
}
.subtitle {
    color:gray;
}
.card {
    background-color:#f5f7fa;
    padding:20px;
    border-radius:10px;
    margin-bottom:20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-title">🛡 HealthShield AI</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">AI Powered Early Disease Detection System</p>', unsafe_allow_html=True)

st.divider()

# ======================
# VOICE HEALTH ASSISTANT
# ======================

st.subheader("🎤 Voice Health Assistant")

symptom = st.text_input("Speak symptoms OR type here")

if st.button("Start Voice"):
    st.warning("Voice recording not detected. Please type symptoms.")

if symptom:

    st.success(f"You said: {symptom}")

    if "chest" in symptom or "heart" in symptom:
        st.warning("⚠ Possible heart issue detected")

    elif "sugar" in symptom or "diabetes" in symptom:
        st.warning("⚠ Possible diabetes risk detected")

    elif "kidney" in symptom:
        st.warning("⚠ Possible kidney issue detected")

    else:
        st.info("No major issue detected")

st.divider()

# ======================
# BMI CALCULATOR
# ======================

st.subheader("📏 BMI Calculator")

col1, col2 = st.columns(2)

with col1:
    height = st.number_input("Height (meters)", value=1.70)

with col2:
    weight = st.number_input("Weight (kg)", value=70.0)

bmi = weight / (height ** 2)

st.write(f"### BMI: {bmi:.2f}")

if bmi < 18.5:
    st.info("Underweight")

elif bmi < 25:
    st.success("Normal weight")

elif bmi < 30:
    st.warning("Overweight")

else:
    st.error("Obese")

st.divider()

# ======================
# HEART RISK VISUALIZATION
# ======================

st.subheader("📊 Heart Risk Visualization")

age = st.slider("Age", 20, 80, 30)
bp = st.slider("Blood Pressure", 80, 180, 120)
chol = st.slider("Cholesterol", 100, 300, 200)
hr = st.slider("Heart Rate", 50, 180, 80)

risk = (age + bp + chol/2 - hr) / 300
risk = max(0, min(1, risk))

st.progress(risk)

if risk > 0.6:
    st.error(f"High Risk ({risk:.2f})")

elif risk > 0.3:
    st.warning(f"Moderate Risk ({risk:.2f})")

else:
    st.success(f"Low Risk ({risk:.2f})")

# ======================
# RISK CHART
# ======================

fig, ax = plt.subplots()

ax.bar(["Risk"], [risk])
ax.set_ylim(0,1)
ax.set_ylabel("Probability")

st.pyplot(fig)

st.divider()

# ======================
# FOOTER
# ======================

st.markdown("### 👨‍⚕ Doctor Recommendation")

if risk > 0.6:
    st.error("Please consult a cardiologist immediately.")

elif risk > 0.3:
    st.warning("Lifestyle changes recommended.")

else:
    st.success("Your health looks good!")

st.markdown("---")

st.caption("HealthShield AI | Hackathon Demo Project")