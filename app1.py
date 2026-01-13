import streamlit as st
st.title("some basic commands")
name = st.text_input("Enter your name:")
if st.button("Submit"):
    st.write(f"Hello, {name}!")
    st.write("hello",name)