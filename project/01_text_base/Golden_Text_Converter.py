import streamlit as st

st.set_page_config(layout="wide") # Optional: use wide mode for better display

# Custom CSS for the golden text effect
# The effect uses a linear gradient background clipped to the text shape
gold_text_css = """
<style>
.golden-text {
    font-size: 72px; /* Adjust font size as needed */
    font-weight: bold;
    background: linear-gradient(to right, #bf953f, #fcf6ba, #b38728, #fbf5b3, #aa771c);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    letter-spacing: 2px;
}
</style>
"""

# Inject the CSS into the Streamlit app
st.markdown(gold_text_css, unsafe_allow_html=True)

# Function to display the text with the golden effect
def display_golden_text(text_content):
    # Use a div with the custom class to apply the golden text style
    st.markdown(f'<div class="golden-text">{text_content}</div>', unsafe_allow_html=True)

# --- Application Usage ---
st.title("Streamlit Golden Text Converter")

# Text input for the user
user_text = st.text_input("Enter text to convert to golden:", "Hello, Golden Text!")

# Display the converted text
if user_text:
    display_golden_text(user_text)
else:
    display_golden_text("Please enter some text")

# Example of using standard Streamlit markdown colors
st.markdown("---")
st.markdown("Standard Streamlit colors:")
st.markdown("This is :orange[orange] text.")
st.markdown("This is :yellow[yellow] text.")
