import streamlit as st

st.set_page_config(page_title="AI Sandbox", layout="centered")

st.title("AI Sandbox App")
st.write("Environment is working ?")

name = st.text_input("Enter your name")

if name:
    st.success(f"Welcome, {name}! You're ready to build apps.")
