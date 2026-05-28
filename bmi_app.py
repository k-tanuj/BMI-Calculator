import streamlit as st

with open("styles.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",unsafe_allow_html=True
    )

st.title("BMI Calculator")
st.header("Hello User, Welcome to the BMI Calculator App")
st.subheader("Please enter your weight and height to calculate your BMI")

weight = st.number_input("Enter your weight in kilograms: ")
height = st.number_input("Enter your height in Centimeters: ")

if st.button("Calculate BMI"):

    height = height / 100

    bmi = weight / (height * height)

    if bmi < 18.5:
        result = "Underweight"

    elif bmi >= 18.5 and bmi <= 24.9:
        result ="Normal"

    elif bmi >= 25 and bmi <= 29.9:
        result ="Overweight"

    else:
        result ="Obesity"

    st.markdown(
        f"<div class='result'>Your BMI is: {round(bmi,2)} and you are classified as: {result}</div>",
         unsafe_allow_html=True
    )

