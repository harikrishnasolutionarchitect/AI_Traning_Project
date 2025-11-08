import streamlit as st

st.header("Side-by-side buttons")
col1, col2, col3 = st.columns(3)

with col1:
    button1 = st.button('Open1')
with col2:
    button2 = st.button('Open2')
with col3:
    button3 = st.button('Open3')

if button1:
    st.write("You clicked Open1!")
if button2:
    st.write("You clicked Open2!")
if button3:
    st.write("You clicked Open3!")
