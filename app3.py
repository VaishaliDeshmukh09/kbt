import streamlit as st 
st.title("Basic Calculator")
num1=st.number_input("Enter your first Number1" )
num2=st.number_input("Enter your first Number2" )
op=st.selectbox("Choose Operations ",["Addition", "Subtraction","Multiplication","Division"])

if st.button("Caluclate"):
    if op=="Addition":
        st.write(num1+num2)
    elif op=="Subtracion":
        st.write(num1-num2)
    elif op=="Multiplication":
        st.write(num1*num2)
    elif op=="Division":
       if num2 !=0:
           st.write(num1/num2)
       else:
           st.write("Cannot divide by 0")