import streamlit as st
import pandas as pd
from datetime import datetime

# Initialize session state for user authentication and data
if 'authenticated' not in st.session_state:
    st.session_state['authenticated'] = False
if 'user_data' not in st.session_state:
    # A simple way to store user data. In a real application, you would use a database.
    st.session_state['user_data'] = pd.DataFrame(columns=['username', 'email', 'password', 'last_login'])

# --- Functions for authentication ---
def authenticate(email, password):
    """
    Checks if the provided email and password match an existing user.
    Returns the user's data if a match is found, otherwise None.
    """
    user_row = st.session_state['user_data'][(st.session_state['user_data']['email'] == email) & (st.session_state['user_data']['password'] == password)]
    if not user_row.empty:
        # Update last login time
        st.session_state['user_data'].loc[user_row.index, 'last_login'] = datetime.now()
        return user_row.iloc[0]
    return None

def register_user(username, email, password):
    """
    Registers a new user if the email is not already in use.
    Returns True on success, False if the email is already registered.
    """
    if email in st.session_state['user_data']['email'].values:
        return False
    
    new_user = pd.DataFrame([{'username': username, 'email': email, 'password': password, 'last_login': datetime.now()}])
    st.session_state['user_data'] = pd.concat([st.session_state['user_data'], new_user], ignore_index=True)
    return True

def show_registration_form(col):
    """Displays the user registration form in the specified column."""
    with col.form("registration_form"):
        st.subheader("Create a New Account")
        new_username = st.text_input("Username")
        new_email = st.text_input("Email")
        new_password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        
        submitted_reg = st.form_submit_button("Sign Up")
        
        if submitted_reg:
            if new_password != confirm_password:
                st.error("Passwords do not match.")
            elif not new_username or not new_email or not new_password:
                st.error("Please fill out all fields.")
            else:
                if register_user(new_username, new_email, new_password):
                    st.success("Registration successful! Please log in.")
                    st.experimental_rerun()  # Rerun to clear form and show login success message
                else:
                    st.error("This email is already registered.")

def show_login_form(col):
    """Displays the user login form in the specified column."""
    with col.form("login_form"):
        st.subheader("Login to Your Account")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        
        submitted_login = st.form_submit_button("Log In")

        if submitted_login:
            user = authenticate(email, password)
            if user:
                st.session_state['authenticated'] = True
                st.session_state['username'] = user['username']
                st.session_state['last_login'] = user['last_login']
                st.success(f"Welcome back, {user['username']}!")
                st.experimental_rerun()
            else:
                st.error("Invalid email or password.")

# --- App Layout ---
st.title("Registration and Login")

if not st.session_state['authenticated']:
    # Use st.columns to place forms side by side
    col1, col2 = st.columns(2)
    
    show_login_form(col1)
    show_registration_form(col2)
    
else:
    st.success(f"You are logged in as {st.session_state['username']}.")
    st.info(f"Your last login was at: {st.session_state['last_login']}")

    st.write("---")
    st.subheader("Your Secure Content")
    st.write("This is a protected area visible only to logged-in users.")
    st.write("You can add your dashboard, reports, or other app features here.")
    
    # Log out button
    if st.button("Log Out"):
        st.session_state['authenticated'] = False
        st.session_state.pop('username', None)
        st.session_state.pop('last_login', None)
        st.success("You have been logged out.")
        st.experimental_rerun()
