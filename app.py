import streamlit as st

st.set_page_config(
    page_title="Smart Calculator",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Smart Calculator")
st.caption("Supports Addition, Subtraction, Multiplication, Division & Exponent")

# ---- Continue / Stop Logic (replaces while True) ----
if "run" not in st.session_state:
    st.session_state.run = True

if not st.session_state.run:
    st.warning("Calculator stopped. Refresh the page to start again.")
    st.stop()

stop = st.radio(
    "Do you want to continue?",
    options=["Continue", "Stop"],
    horizontal=True
)

if stop == "Stop":
    st.session_state.run = False
    st.success("Loop stopped successfully.")
    st.stop()

# ---- Operator Selection ----
st.subheader("Choose Operation")

operator = st.selectbox(
    "Select an operator",
    ["+", "-", "*", "/", "**"],
    format_func=lambda x: {
        "+": "Addition (+)",
        "-": "Subtraction (-)",
        "*": "Multiplication (*)",
        "/": "Division (/)",
        "**": "Exponent (**)"
    }[x]
)

st.divider()

# ---- ADDITION ----
if operator == "+":
    values = st.text_input(
        "Enter numbers separated by comma",
        placeholder="Example: 10,20,30"
    )

    if st.button("Calculate"):
        try:
            values = values.split(",")
            result = 0
            for i in values:
                result = result + float(i)
            st.success(f"Result: {result:0.0f}")
        except:
            st.error("Please enter valid numeric values.")

# ---- SUBTRACTION ----
elif operator == "-":
    num1 = st.number_input("Enter first number", step=1.0)
    num2 = st.number_input("Enter second number", step=1.0)

    if st.button("Calculate"):
        if num1 > num2:
            result = num1 - num2
            st.success(f"Result: {result:0.0f}")
        elif num1 < num2:
            st.success(f"Result: {num2 - num1:0.0f}")
        else:
            st.info(f"{num1} and {num2} are equal and difference would be zero")

# ---- MULTIPLICATION ----
elif operator == "*":
    values = st.text_input(
        "Enter numbers separated by comma",
        placeholder="Example: 2,3,4"
    )

    if st.button("Calculate"):
        try:
            values = values.split(",")
            result = 1
            for i in values:
                result = result * float(i)
            st.success(f"Result: {result:0.0f}")
        except:
            st.error("Please enter valid numeric values.")

# ---- DIVISION ----
elif operator == "/":
    num1 = st.number_input("Enter first number", step=1.0)
    num2 = st.number_input("Enter second number", step=1.0)

    if st.button("Calculate"):
        if num2 != 0:
            result = num1 / num2
            st.success(f"Result: {result:0.1f}")
        else:
            st.error("You can't divide by zero")

# ---- EXPONENT ----
elif operator == "**":
    num1 = st.number_input("Enter base value", step=1.0)
    num2 = st.number_input("Enter exponent value", step=1.0)

    if st.button("Calculate"):
        if num2 != 0:
            result = num1 ** num2
            if int(result) == result:
                st.success(f"Result: {int(result)}")
            else:
                st.success(f"Result: {float(result):0.2f}")
        else:
            st.success("Result: 1")
