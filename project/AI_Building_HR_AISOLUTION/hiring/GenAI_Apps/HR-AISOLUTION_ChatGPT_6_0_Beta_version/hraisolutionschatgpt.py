import openai
import streamlit as st
from dotenv import load_dotenv
import os
#https://www.zestminds.com/blog/build-ai-chatbot-openai-streamlit/#:~:text=Example:%20with%20st.sidebar:,):%20response%20=%20generate_response(user_input)
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_response(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response["choices"][0]["message"]["content"]

# Streamlit UI
st.set_page_config(page_title="AI Chatbot", layout="wide")
st.title("💬 HR_AISOLUTIONS - AI Chatbot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("You:", "Hello, how are you?")

if st.button("Send") and user_input:
    response = generate_response(user_input)
    st.session_state.chat_history.append(("You", user_input))
    st.session_state.chat_history.append(("Bot", response))

for sender, message in st.session_state.chat_history:
    st.markdown(f"**{sender}:** {message}")

#Improve the UX (User Experience)
with st.sidebar:
    st.header("Settings")
    openai.api_key = st.text_input("Enter OpenAI API Key", type="password")
    if st.button("Reset Chat"):
        st.session_state.chat_history = []

# Add spinner while waiting for response
with st.spinner("Thinking..."):
    response = generate_response(user_input)