import streamlit as st
st.title("some basic commands like sliders and buttons")
age = st.slider("Select your age:", 0, 100, 25)
st.write("my age is",age )   
city = st.selectbox("Select your city:", ["pune", "solapur", "mumbai", "delhi", "nashik"])
st.write("I live in", city)
    

    AIzaSyCuPXj_ZuOqP2kuChVajVZ0LXPHVKI7P8A