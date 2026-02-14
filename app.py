import streamlit as st

# Setting the page title
st.title("My First GitHub Web App! 🚀")

# Short description
st.write("Welcome! This is my first web application created using Python, GitHub, and Streamlit.")

# Taking user input
user_name = st.text_input("What is your name?")

# Conditional logic to display a message
if user_name:
    st.success(f"Hello {user_name}! You have successfully deployed your first app.")

# Adding an interactive button
if st.button('Click for a Surprise!'):
    st.balloons()
    st.write("Great job! Keep coding.")
