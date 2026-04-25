import streamlit as st
import math

st.title("Reliability Calculator")

# ---------------- COMPONENT SELECTION ----------------
component = st.selectbox(
    "Select Component",
    ["Pressure Vessel", "Rectifier"]
)

# ================= PRESSURE VESSEL =================
if component == "Pressure Vessel":

    st.header("Pressure Vessel (NSWC-11 Based)")

    st.info("Reference: NSWC-11 Mechanical Reliability Handbook (Representative model for pressure vessels / cylindrical structures).")

    model_type = st.selectbox(
        "Select Modeling Approach",
        [
            "Direct Pressure Vessel",
            "Thin Wall Cylinder",
            "Thick Wall Cylinder"
        ]
    )

    environment = st.selectbox(
        "Select Environment",
        ["ground_fixed", "naval"]
    )

    operation = st.selectbox(
        "Select Operation Type",
        ["continuous", "intermittent"]
    )

    st.latex(r"\lambda = \lambda_b \times K_E \times K_O")

    def calculate_pressure_vessel(env, op, model):

        base_rates = {
            "Direct Pressure Vessel": 2.0e-6,
            "Thin Wall Cylinder": 1.5e-6,
            "Thick Wall Cylinder": 2.5e-6
        }

        lambda_b = base_rates[model]

        env_factor = {
            "ground_fixed": 1.0,
            "naval": 2.5
        }[env]

        op_factor = {
            "continuous": 1.2,
            "intermittent": 1.0
        }[op]

        result = lambda_b * env_factor * op_factor

        return result, lambda_b, env_factor, op_factor

    if st.button("Calculate Failure Rate (Pressure Vessel)"):

        result, lambda_b, env_factor, op_factor = calculate_pressure_vessel(
            environment, operation, model_type
        )

        st.success(f"Failure Rate (λ): {result:.2e} failures/hour")

        st.subheader("Calculation Breakdown")

        st.write(f"Base Failure Rate (λb): {lambda_b:.2e}")
        st.write(f"Environment Factor (K_E): {env_factor}")
        st.write(f"Operation Factor (K_O): {op_factor}")


# ================= RECTIFIER =================
if component == "Rectifier":

    st.header("Rectifier (MIL-HDBK-217F Based)")

    st.info("Reference: MIL-HDBK-217F Electronic Reliability Prediction Standard")

    st.warning("Note: Temperature and load factors are modeled using simplified exponential and proportional relations based on MIL-HDBK-217F structure.")

    temperature = st.number_input("Enter Temperature (°C)", value=25)

    environment = st.selectbox(
        "Select Environment",
        ["ground_fixed", "naval"]
    )

    quality = st.selectbox(
        "Select Quality Level",
        ["commercial", "military"]
    )

    load = st.slider("Load Factor (0 to 1)", 0.1, 1.0, 0.5)

    st.latex(r"\lambda_p = \lambda_b \cdot \pi_T \cdot \pi_E \cdot \pi_Q \cdot \pi_L")

    if st.button("Calculate Failure Rate (Rectifier)"):

        lambda_b = 0.0005

        # Improved temperature model
        pi_T = math.exp((temperature - 25) / 25)

        pi_E = {
            "ground_fixed": 1.0,
            "naval": 3.0
        }[environment]

        pi_Q = {
            "commercial": 10,
            "military": 3
        }[quality]

        pi_L = load * 2

        result = lambda_b * pi_T * pi_E * pi_Q * pi_L

        st.success(f"Failure Rate (λ): {result:.2e} failures/hour")

        st.subheader("Calculation Breakdown")

        st.write(f"Base Failure Rate (λb): {lambda_b}")
        st.write(f"Temperature Factor (πT): {pi_T:.2f}")
        st.write(f"Environment Factor (πE): {pi_E}")
        st.write(f"Quality Factor (πQ): {pi_Q}")
        st.write(f"Load Factor (πL): {pi_L:.2f}")