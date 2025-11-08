import streamlit as st

# Initialize session state with an immutable tuple if it doesn't exist
if 'user_coordinates' not in st.session_state:
    # (latitude, longitude)
    st.session_state['user_coordinates'] = (34.0522, -118.2437)

st.write("Current Coordinates (tuple):", st.session_state['user_coordinates'])

# To "update" the coordinates, you must create a new tuple and reassign it
if st.button("Update Coordinates"):
    new_lat = st.session_state['user_coordinates'][0] + 0.01
    new_lon = st.session_state['user_coordinates'][1] + 0.01
    st.session_state['user_coordinates'] = (new_lat, new_lon) # Creates a new tuple
#    st.experimental_rerun() # Rerun the script to see the change displayed
    st.rerun() # Rerun the script to see the change displayed
