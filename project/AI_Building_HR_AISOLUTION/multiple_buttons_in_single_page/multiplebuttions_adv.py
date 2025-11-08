import streamlit as st

# Initialize session state variables
if 'selected_button' not in st.session_state:
    st.session_state.selected_button = None

def handle_button_click(button_name):
    """A callback function to update the session state."""
    st.session_state.selected_button = button_name

st.title("Multiple Buttons with Session State")

# Create buttons with a callback function
col1, col2, col3 = st.columns(3)

with col1:
    st.button("Apple", on_click=handle_button_click, args=("Apple",))
with col2:
    st.button("Banana", on_click=handle_button_click, args=("Banana",))
with col3:
    st.button("Cherry", on_click=handle_button_click, args=("Cherry",))

# Display the action based on the selected button
if st.session_state.selected_button:
    st.write(f"You have selected: {st.session_state.selected_button}")

    # You can conditionally render other content here
    if st.session_state.selected_button == "Apple":
        st.success("🍎 Apples are a great source of Vitamin C.")
    elif st.session_state.selected_button == "Banana":
        st.success("🍌 Bananas are known for their potassium.")
    elif st.session_button.selected_button == "Cherry":
        st.success("🍒 Cherries are a tasty stone fruit.")