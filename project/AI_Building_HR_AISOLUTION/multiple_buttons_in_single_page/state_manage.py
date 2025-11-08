import streamlit as st

# Initialize session state for user input
if 'user_name' not in st.session_state:
    st.session_state.user_name = ""

def save_callback():
    """Callback to handle the form submission."""
    # The form input is automatically saved to session state using the 'key'
    st.success(f"Saved input: {st.session_state.user_name}")

def clear_callback():
    """Callback to clear the form and session state."""
    st.session_state.user_name = ""
    st.info("Form cleared!")

st.title("Form and Session State Demo")

# Use a form to batch the input and buttons
with st.form(key="user_form"):
    st.subheader("User Information")
    
    # Text input with a key to save its value to session state
    st.text_input("Enter your name", key="user_name")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Save button uses an on_click callback
        st.form_submit_button(
            label="Save", 
            on_click=save_callback
        )
        
    with col2:
        # Clear button uses its own on_click callback
        st.form_submit_button(
            label="Clear", 
            on_click=clear_callback
        )
