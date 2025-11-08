import streamlit as st

st.title("Link Buttons with Icons and Images")

# Button with a Material Symbol icon
st.link_button("Go to Streamlit Docs", url="https://docs.streamlit.io", icon=":material/open_in_new:")

# Button with an image link in the label
st.link_button("Go to the Streamlit favicon", url="https://docs.streamlit.io/favicon.svg")
