import streamlit as st
from dataclasses import dataclass, replace

@dataclass(frozen=True) # Setting frozen=True makes the instance immutable
class UserProfile:
    name: str
    age: int
    city: str

# Initialize session state with a UserProfile object if it doesn't exist
if 'user_profile' not in st.session_state:
    st.session_state['user_profile'] = UserProfile(name="RajaShekar", age=20, city="AKP")
    st.session_state['user_profile'] = UserProfile(name="Hruday", age=20, city="AKP")

st.write("Current Profile:", st.session_state['user_profile'])

# To "update" the profile, use the `replace` function to create a new instance
if st.button("Celebrate Birthday"):
    current_profile = st.session_state['user_profile']
    # 'replace' creates a new object with specified field values changed
    new_profile = replace(current_profile, age=current_profile.age + 1)
    st.session_state['user_profile'] = new_profile # Assign the new, immutable object
    #st.experimental_rerun() # Rerun the script
    st.rerun() # Rerun the script

# Trying to directly modify a frozen dataclass will raise an error
try:
    st.session_state['user_profile'].age = 31
except Exception as e:
    st.info(f"Cannot modify directly (raises AttributeError): {e}")
