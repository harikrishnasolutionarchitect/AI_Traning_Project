import streamlit as st

st.title("Streamlit Buttons with Built-in Icons")

col1, col2 = st.columns(2)

with col1:
    if st.button("Click me!", icon="😃"):
        st.success("You clicked the emoji button!")

with col2:
    if st.button("Download", icon=":material/download:"):
        st.success("You clicked the Material Symbol button!")
