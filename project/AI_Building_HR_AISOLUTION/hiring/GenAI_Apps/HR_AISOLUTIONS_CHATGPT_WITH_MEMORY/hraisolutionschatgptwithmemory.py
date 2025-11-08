import streamlit as st
import openai

# Retrieve the OpenAI API key from Streamlit's secrets
openai.api_key = st.secrets["openai"]["api_key"]

# Set the page title and icon
st.set_page_config(page_title="Streamlit Chatbot", page_icon="🤖")
st.title("HR_AISOLUTIONS Chatbot with memory")
st.caption("HR_AISOLUTIONS chatbot with memory - Display all previous messages from the chat history")

# Initialize chat history if it doesn't exist in the session state
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "assistant", "content": "How can I help you?"}
    ]

# Display all previous messages from the chat history
for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input and append it to the chat history
if prompt := st.chat_input("What is up - HR_AISOLUTIONS Chatbot with memory.....?????"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call OpenAI API to generate a response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # Use st.spinner for a loading animation while the model is thinking
        with st.spinner("HR_AISOLUTIONS Chatbot with memory --- Thinking...????"):
            #for chunk in openai.chat.completions.create(
            for chunk in openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
                stream=True,
            ):
                # Stream the response by appending each chunk
                full_response += chunk.choices[0].delta.content or ""
                message_placeholder.markdown(full_response + "▌")
            message_placeholder.markdown(full_response)

    # Append the full assistant response to the chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
