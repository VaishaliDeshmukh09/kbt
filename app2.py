import streamlit as st
st.title("Welcome to basic Streamlite app")

age=st.slider("Select YOur age: ",1,100)
city=st.selectbox("Select your city", ["Delhi ", "Mumbai","Nashik" ])

if st.button ("Show Details"):
    st.write("Age:",age)
    st.write("city", city)
