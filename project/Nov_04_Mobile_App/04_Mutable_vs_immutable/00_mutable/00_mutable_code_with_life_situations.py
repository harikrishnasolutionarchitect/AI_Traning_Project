import streamlit as st

# 1. Initialize mutable state (a list) in session_state
if 'todo_list' not in st.session_state:
    st.session_state.todo_list = [] # The list is a mutable object

st.title("Mutable To-Do List")

# 2. Input for new tasks
new_task = st.text_input("Enter a new task:")

# 3. Button to add task to the mutable list
if st.button("Add Task"):
    if new_task:
        # Append to the mutable list in session state
        st.session_state.todo_list.append(new_task)
        new_task = "" # Clear the input box (though this variable is local and resets anyway)

# 4. Display the persistent list
st.write("Current To-Do List:")
# Iterate over a copy for display or direct modification in callback if needed
for i, task in enumerate(st.session_state.todo_list):
    col1, col2 = st.columns([3, 1])
    with col1:
        st.write(f"- {task}")
    with col2:
        # Example of how to use callbacks for interactions that modify the list
        if st.button("Done", key=f"done_{i}"):
            # Remove the task from the mutable list
            st.session_state.todo_list.pop(i)
            #st.experimental_rerun() # Rerun the app to update the display immediately
            st.rerun() # Rerun the app to update the display immediately

# Optional: Display the raw session state (for debugging)
st.markdown("---")
st.write("Session State (for debugging):", st.session_state)
