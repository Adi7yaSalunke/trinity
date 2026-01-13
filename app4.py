import streamlit as st
import google.generativeai as genai

st.title("welcome to my streamlit app ")
user_input = st.text_input("ask me any thing:")
genai.configure(api_key="AIzaSyCuPXj_ZuOqP2kuChVajVZ0LXPHVKI7P8A")

model=genai.GenerativeModel("models/gemini-2.5-flash")
if user_input:
    response=model.generate_content(user_input)
    st.write("response:", response.text)
    