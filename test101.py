import streamlit as st

# Set page config
st.set_page_config(page_title="Simple Data Dashboard", layout="wide")

# Title
st.title("📊 Simple Data Dashboard")
st.write("This is a basic Streamlit app with simple data visualization.")

# Sidebar
st.sidebar.header("Dashboard Settings")
st.sidebar.write("Welcome to the dashboard!")

# Section 1: Text and Numbers
st.header("1. Basic Information")
st.write("### Sample Data")
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [25, 30, 35, 28, 32],
    "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"],
    "Score": [85, 92, 78, 88, 95]
}

# Display as table
st.write("**Data Table:**")
st.write(data)

# Section 2: Metrics
st.header("2. Key Metrics")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="Total Users", value=5, delta=2)

with col2:
    st.metric(label="Average Age", value=30, delta=-2)

with col3:
    st.metric(label="Highest Score", value=95, delta=5)

with col4:
    st.metric(label="Average Score", value=87.6, delta=2)

# Section 3: Lists and Information
st.header("3. Additional Information")

st.subheader("Cities in Dataset:")
cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
for i, city in enumerate(cities, 1):
    st.write(f"{i}. {city}")

# Section 4: Code Display
st.header("4. Sample Code")
code_example = """
# Example Python code
def greet(name):
    return f"Hello, {name}!"

message = greet("Streamlit")
print(message)
"""
st.code(code_example, language="python")

# Section 5: Interactive Elements
st.header("5. Simple Interactions")

name = st.text_input("Enter your name:", "Guest")
st.write(f"Hello, **{name}**! 👋")

age = st.slider("Select an age:", min_value=1, max_value=100, value=25)
st.write(f"You selected age: **{age}**")

option = st.selectbox(
    "Choose your favorite city:",
    ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
)
st.write(f"You selected: **{option}**")

# Footer
st.divider()
st.write("---")
st.write("*Simple Streamlit Dashboard - No extra libraries required* ✨")