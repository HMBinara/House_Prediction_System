import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("house_price_model.pkl", "rb"))

st.title("🏠 Boston House Price Prediction App")
st.markdown("Enter the following details to predict the house price (in $1000s):")

CRIM = st.number_input("CRIM (per capita crime rate by town)", 0.0, 100.0, 0.1)
ZN = st.number_input("ZN (residential land zoned > 25,000 sq.ft.)", 0.0, 100.0, 0.0)
INDUS = st.number_input("INDUS (non-retail business acres per town)", 0.0, 30.0, 5.0)
CHAS = st.selectbox("CHAS (Charles River bounds?)", [0, 1])
NOX = st.number_input("NOX (nitric oxides concentration)", 0.0, 1.0, 0.5)
RM = st.number_input("RM (average number of rooms per dwelling)", 1.0, 10.0, 5.0)
AGE = st.number_input("AGE (proportion of old owner-occupied units)", 0.0, 100.0, 50.0)
DIS = st.number_input("DIS (distance to employment centres)", 0.0, 15.0, 5.0)
RAD = st.number_input("RAD (index of accessibility to highways)", 1, 24, 1)
TAX = st.number_input("TAX (property-tax rate per $10,000)", 100, 800, 300)
PTRATIO = st.number_input("PTRATIO (pupil-teacher ratio)", 10.0, 30.0, 15.0)
B = st.number_input("B (1000*(Bk - 0.63)^2)", 0.0, 400.0, 300.0)
LSTAT = st.number_input("LSTAT (% lower status population)", 0.0, 40.0, 10.0)

col1, col2 = st.columns([1, 1])
if col1.button("Predict Price"):
    input_data = np.array([[CRIM, ZN, INDUS, CHAS, NOX, RM, AGE, DIS,
                            RAD, TAX, PTRATIO, B, LSTAT]])
    prediction = model.predict(input_data)
    st.success(f"💰 Predicted House Price: ${prediction[0]*1000:,.2f}")

if col2.button("🔄 Reset Values"):
    st.rerun()
