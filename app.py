import streamlit as st
import pandas as pd
import joblib as jb


#load_model

model = jb.load("notebooks/model.pkl")

#load feature columns

feature_columns = jb.load("notebooks/features_columns.pkl")


st.title("Customer Churn Prediction")

st.write(
    "Predict whether a telecom customer is likely to churn."
)

#user inputs
tenure = st.slider("Tenure Months", 0,72,12)

monthly_charges = st.number_input("Monthly Charges",min_value=0.0,value=70.0)

contract = st.selectbox("Contract",[
        "Month-to-month",
        "One year",
        "Two year"
    ]
)

internet_service = st.selectbox(
    "Internet Service",
    [
        "DSL",
        "Fiber optic",
        "No"
    ]
)

paperless = st.selectbox(
    "Paperless Billing",
    [
        "Yes",
        "No"
    ]
)

input_data = pd.DataFrame(
    0,
    index=[0],
    columns=feature_columns
)

# Numeric Features
if "tenure" in input_data.columns:
    input_data["tenure"] = tenure

if "MonthlyCharges" in input_data.columns:
    input_data["MonthlyCharges"] = monthly_charges

# Contract
contract_col = f"Contract_{contract}"

if contract_col in input_data.columns:
    input_data[contract_col] = 1

# Internet
internet_col = f"InternetService_{internet_service}"

if internet_col in input_data.columns:
    input_data[internet_col] = 1

# Paperless Billing
paperless_col = f"PaperlessBilling_{paperless}"

if paperless_col in input_data.columns:
    input_data[paperless_col] = 1

if st.button("Predict Churn"):

    churn_prob = model.predict_proba(
        input_data
    )[0][1]

    prediction = model.predict(
        input_data
    )[0]

    st.metric(
    "Churn Probability",
    f"{churn_prob:.2%}"
        )
    if churn_prob >= 0.7:
        st.error("🔴 High Risk")

    elif churn_prob >= 0.4:
        st.warning("🟡 Medium Risk")

    else:
        st.success("🟢 Low Risk")
    
    if churn_prob >= 0.7:

        st.markdown("""
        ### Recommended Actions

        - Offer retention discount
        - Provide loyalty rewards
        - Customer success outreach
        - Upgrade package offer
        """)

    elif churn_prob >= 0.4:

        st.markdown("""
        ### Recommended Actions

        - Personalized offers
        - Engagement campaigns
        """)

    else:

        st.markdown("""
        ### Recommended Actions

        - Continue regular engagement
        """)

    if prediction == 1:
        st.error(
            "High Risk Customer"
        )

        st.write(
            "Recommended Action:"
        )

        st.write(
            "- Offer discount"
        )

        st.write(
            "- Provide loyalty rewards"
        )

        st.write(
            "- Customer retention outreach"
        )

    else:
        st.success(
            "Low Risk Customer"
        )