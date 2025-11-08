import streamlit as st

st.set_page_config(page_title="Mobile Test App", layout="wide")

st.write("""
# My First Mobile-Friendly App for Artificial Intelligence - ai-school.io app 
Hello *ai-school app!* This app is best viewed on a mobile browser(Beta Version - Implementation Face).
""")

# Add some interactive widgets
st.sidebar.header("Configuration")
user_name = st.sidebar.text_input("Enter your name")
if user_name:
    st.write(f"Welcome, {user_name}!")

# Use columns for layout that adjusts to screen size
col1, col2 = st.columns(2)

with col1:
    st.subheader("Column 1")
    st.write("This is some content in the first column.")
    st.button("Click me")

with col2:
    st.subheader("Column 2")
    st.write("This is some content in the second column.")
    st.checkbox("Check me")

# A simple chart
import pandas as pd
import numpy as np

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)

st.line_chart(chart_data)
