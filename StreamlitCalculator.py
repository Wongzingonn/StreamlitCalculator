import streamlit as st

st.number_input("Enter a number", key="num1")
st.number_input("Enter another number", key="num2")

st.selectbox("Choose an operation", ["+", "-", "*", "/"], key="operation")

st.button("Calculate", on_click=lambda: st.session_state.update(result=eval(f"{st.session_state.num1} {st.session_state.operation} {st.session_state.num2}")))

# Displays an st.error() message if the user tries to divide by zero.
if st.session_state.operation == "/" and st.session_state.num2 == 0:
    st.error("Error: Division by zero is not allowed.")