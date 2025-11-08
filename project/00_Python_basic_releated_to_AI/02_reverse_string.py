import streamlit as st

st.title("String Reverser using For Loop")

original_string = st.text_input("Enter a string:")

def reverse_string_for_loop(s):
    reversed_s = ""
    for char in s:
        reversed_s = char + reversed_s
    return reversed_s

if original_string:
    reversed_result = reverse_string_for_loop(original_string)
    st.write(f"Original String: **{original_string}**")
    st.write(f"Reversed String: **{reversed_result}**")