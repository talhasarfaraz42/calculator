import streamlit as st

st.title("Sasta Calculator")

num1 = st.number_input("Enter First number :")
num2 = st.number_input("Enter Second number :")
op = st.selectbox("Choose operator",["+","-","*","/"])

if op == "+":
    st.success(num1+num2)
elif op == "-":
    st.success(num1-num2)
elif op == "*":
    st.success(num1*num2)
elif op == "/":
    st.success(num1/num2)
else:
    st.error("Syntax Error")