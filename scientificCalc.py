import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator", page_icon="🧮")
st.title("Scientific Calculator")
st.write("A simple scientific calculator built with Streamlit.")

# Input number boxes
col1, col2 = st.columns(2)
with col1:
    num1 = st.number_input("Enter first number", value=0.0)
with col2:
    num2 = st.number_input("Enter second number (use only if needed)", value=0.0)

# Operation selector
operation = st.selectbox(
    "Select Operation",
    [
        "Add (+)",
        "Subtract (-)",
        "Multiply (*)",
        "Divide (/)",
        "Power (x^y)",
        "Square Root (√x)",
        "Log (log10)",
        "Natural Log (ln)",
        "Sin(x)",
        "Cos(x)",
        "Tan(x)",
        "Factorial (x!)"
    ]
)

# Calculate
if st.button("Calculate"):
    try:
        if operation == "Add (+)":
            result = num1 + num2

        elif operation == "Subtract (-)":
            result = num1 - num2

        elif operation == "Multiply (*)":
            result = num1 * num2

        elif operation == "Divide (/)":
            if num2 == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            result = num1 / num2

        elif operation == "Power (x^y)":
            result = math.pow(num1, num2)

        elif operation == "Square Root (√x)":
            if num1 < 0:
                raise ValueError("Cannot take square root of negative number")
            result = math.sqrt(num1)

        elif operation == "Log (log10)":
            if num1 <= 0:
                raise ValueError("Log input must be positive")
            result = math.log10(num1)

        elif operation == "Natural Log (ln)":
            if num1 <= 0:
                raise ValueError("ln input must be positive")
            result = math.log(num1)

        elif operation == "Sin(x)":
            result = math.sin(math.radians(num1))

        elif operation == "Cos(x)":
            result = math.cos(math.radians(num1))

        elif operation == "Tan(x)":
            result = math.tan(math.radians(num1))

        elif operation == "Factorial (x!)":
            if num1 < 0 or int(num1) != num1:
                raise ValueError("Factorial requires a non-negative integer")
            result = math.factorial(int(num1))

        st.success(f"Result: {result}")

    except Exception as e:
        st.error(str(e))
