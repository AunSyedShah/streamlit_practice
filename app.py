import streamlit as st

st.title("My Simple Streamlit App in Docker")
st.write("Hello! This is running inside a Docker container.")

number = st.number_input("Enter a number:", 0, 100)
st.write("You entered:", number)