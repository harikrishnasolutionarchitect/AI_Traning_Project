import streamlit as st
import json
import os
import hashlib

# File to store user data
USERS_FILE = 'users.json'

def load_users():
    """Load user data from a JSON file."""
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    """Save user data to a JSON file."""
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)

def hash_password(password):
    """Hash the password for secure storage."""
    return hashlib.sha256(password.encode()).hexdigest()

def signup_form():
    """Display the signup form."""
    st.subheader("Create a New Account")
    with st.form("signup_form"):
        new_username = st.text_input("Choose a Username")
        new_email = st.text_input("Enter Email")
        new_password = st.text_input("Create a Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        signup_button = st.form_submit_button("Sign Up")

    if signup_button:
        users = load_users()
        if new_username in users:
            st.error("Username already exists!")
        elif new_password != confirm_password:
            st.error("Passwords do not match!")
        else:
            hashed_password = hash_password(new_password)
            users[new_username] = {
                "email": new_email,
                "password": hashed_password
            }
            save_users(users)
            st.success("Account created successfully! You can now log in.")

def login_form():
    """Display the login form."""
    st.subheader("Login to Your Account")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_button = st.form_submit_button("Log In")

    if login_button:
        users = load_users()
        hashed_password = hash_password(password)
        if username in users and users[username]['password'] == hashed_password:
            st.session_state['logged_in'] = True
            st.session_state['username'] = username
            st.success(f"Welcome, {username}!")
            st.rerun()
        else:
            st.error("Invalid username or password.")

def main():
    st.title("Registration and Login App")

    # Use session state to manage logged-in status
    if 'logged_in' not in st.session_state:
        st.session_state['logged_in'] = False

    if st.session_state['logged_in']:
        st.write(f"Hello, {st.session_state['username']}!")
        if st.button("Log Out"):
            st.session_state['logged_in'] = False
            st.session_state.pop('username', None)
            st.rerun()
    else:
        # Use a select box to toggle between login and signup
        option = st.selectbox("Choose an option", ["Log In", "Sign Up"])
        if option == "Log In":
            login_form()
        elif option == "Sign Up":
            signup_form()

if __name__ == "__main__":
    main()

