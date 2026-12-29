import streamlit as st
import pandas as pd

st.title("Medical Diagnosis")
st.write("Select your symptoms to check possible disease.")
st.warning("This is a student project, not a real doctor.")

fever = st.checkbox("Fever")
cough = st.checkbox("Cough")
headache = st.checkbox("Headache")
body_pain = st.checkbox("Body Pain")
cold = st.checkbox("Cold")

if st.button("Check Disease"):
    if fever and cough and body_pain:
        st.error("Possible Disease: Flu")
    elif fever and headache:
        st.warning("Possible Disease: Viral Fever")
    elif cold and cough:
        st.info("Possible Disease: Common Cold")
    elif headache:
        st.info("Possible Disease: Migraine")
    else:
        st.success("No major disease detected. Take rest.")
    st.write("Please consult a doctor for correct treatment.")

st.subheader("Sample Patients")
data = pd.DataFrame({
    "Age": [25, 40, 30, 55, 22],
    "Symptoms": ["Fever, Cough", "Headache", "Cold, Cough", "Fever, Body Pain", "Normal"],
    "Disease": ["Flu", "Migraine", "Common Cold", "Viral Fever", "Healthy"]
})
st.dataframe(data)
