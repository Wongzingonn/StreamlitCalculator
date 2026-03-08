import streamlit as st

st.number_input("Enter a number", key="num1")
st.number_input("Enter another number", key="num2")

st.selectbox("Choose an operation", ["+", "-", "*", "/"], key="operation")

if st.button("Calculate"):
    if st.session_state.operation == "+":
        result = st.session_state.num1 + st.session_state.num2
    elif st.session_state.operation == "-":
        result = st.session_state.num1 - st.session_state.num2
    elif st.session_state.operation == "*":
        result = st.session_state.num1 * st.session_state.num2
    elif st.session_state.operation == "/":
        if st.session_state.num2 != 0:
            result = st.session_state.num1 / st.session_state.num2
        else:
            result = "Undefined (division by zero)"
    else:
        result = "Invalid operation"

    st.write(f"Result: {result}")

if st.session_state.operation == "/" and st.session_state.num2 == 0:
    st.error("Error: Division by zero is not allowed.")