import streamlit as st
import math

st.title("Reliability Engineering Tool")

# ---------------- GLOBAL INPUT ----------------
t = st.number_input("Mission Time (hours)", value=2500)

# ---------------- CATEGORY ----------------
category = st.selectbox(
    "Select Component Category",
    ["Electrical", "Mechanical"]
)

# ---------------- ELECTRICAL ----------------
if category == "Electrical":

    st.header("Electrical Components (MIL-HDBK-217F)")

    component = st.selectbox(
        "Select Component",
        ["Control Panel", "Rectifier", "Computer", "DDC", "Control Unit", "RGMS"]
    )

    st.subheader("Input Parameters")

    N = st.number_input("Number of Components (N)", value=10)
    lambda_G = st.number_input("Generic Failure Rate λG (failures/10⁶ hrs)", value=0.034)
    pi_Q = st.number_input("Quality Factor πQ", value=1.0)

    st.latex(r"\lambda = N \times (\lambda_G \times \pi_Q)")

    if st.button("Calculate Failure Rate", key="elec_calc"):

        lambda_million = N * (lambda_G * pi_Q)
        lambda_hour = lambda_million * 1e-6

        st.success(f"Failure Rate: {lambda_million} failures per million hours")
        st.success(f"Failure Rate: {lambda_hour:.2e} failures/hour")

        st.session_state["lambda"] = lambda_hour

        st.info("Reference: MIL-HDBK-217F, Page A-2 / A-4 / A-5")

# ---------------- MECHANICAL ----------------
elif category == "Mechanical":

    st.header("Mechanical Components (NSWC-11)")

    component = st.selectbox(
        "Select Component",
        ["Tank / Vessel", "Separator", "Burner", "Manifold"]
    )

    st.subheader("Input Parameters")

    lambda_million = st.number_input(
        "Base Failure Rate λ (failures/10⁶ hrs)",
        value=0.001
    )

    st.write("Note: Values based on NSWC-11 tables")

    if st.button("Calculate Failure Rate", key="mech_calc"):

        lambda_hour = lambda_million * 1e-6

        st.success(f"Failure Rate: {lambda_million} failures per million hours")
        st.success(f"Failure Rate: {lambda_hour:.2e} failures/hour")

        st.session_state["lambda"] = lambda_hour

        st.info("Reference: NSWC-11, Page 15-10 / 22-5")

# ---------------- RELIABILITY ----------------
st.divider()

st.header("Reliability Calculation")

if "lambda" in st.session_state:

    if st.button("Calculate Reliability"):

        λ = st.session_state["lambda"]

        R = math.exp(-λ * t)

        st.success(f"Reliability: {R:.6f}")

        st.latex(r"R = e^{-\lambda t}")

# ---------------- SYSTEM RELIABILITY ----------------
st.divider()

st.header("System Reliability")

num_components = st.number_input("Number of Components in System", min_value=1, value=3)

system_type = st.selectbox(
    "System Configuration",
    ["Series", "Parallel"]
)

component_R = []

for i in range(int(num_components)):
    R_val = st.number_input(f"Component {i+1} Reliability", value=0.99, key=f"R{i}")
    component_R.append(R_val)

if st.button("Calculate System Reliability"):

    if system_type == "Series":
        R_system = 1
        for R in component_R:
            R_system *= R

    elif system_type == "Parallel":
        R_system = 1
        for R in component_R:
            R_system *= (1 - R)
        R_system = 1 - R_system

    st.success(f"System Reliability: {R_system:.6f}")