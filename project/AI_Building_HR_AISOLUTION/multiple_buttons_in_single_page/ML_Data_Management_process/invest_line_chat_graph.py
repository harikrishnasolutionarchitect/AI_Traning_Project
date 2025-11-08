import streamlit as st
import pandas as pd

st.write("""
# Banking Invest Application 
Hello *Investors!*
""")
#df = pd.read_csv("C:\\Users\\hapalakila\\Downloads\\AI_Building\\multiple_buttons_in_single_page\\Finance_data.csv")
df = pd.read_csv("C:\\Users\\hapalakila\\Downloads\\AI_Building\\multiple_buttons_in_single_page\\Original_data.csv", index_col=0)
st.line_chart(df)
number = st.slider("Pick a number", 0, 100)
file = st.file_uploader("Pick a file")
color = st.color_picker("Pick a color")
pets = ["dog", "cat", "panda"]
pet = st.radio("Pick a pet", pets)
date = st.date_input("Pick a date")

st.bar_chart(df, x="GENDER", y="AGE")