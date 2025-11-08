import streamlit as st
import openai
import os
from PIL import Image
import discord 

# 2. Now you can create the client object
#client = discord.Client()
client = discord.Client(intents=discord.Intents.default())

# Set up the Streamlit page configuration
st.set_page_config(page_title="AI Interviewer", page_icon="🤖")

# --- OpenAI API Key Input ---
api_key = st.sidebar.text_input(
    #"Enter your OpenAI API Key",
    "Enter your Skill Sets",
    type="password"
)

# Display a warning if the API key is not entered
if not api_key:
    #st.sidebar.warning("Please enter your OpenAI API key to start the interview.")
    st.sidebar.warning("Please enter your Skill Sets to start the interview.")
else:
    # Initialize the OpenAI client with the provided API key
    openai.api_key = api_key

# Set image path
#image_path = "C:\\Users\\hapalakila\\Downloads\\AI_Building\\hr-aichatGPT\\images\\hr-aisolution_logo.jpg"  # Replace with your image path
#image_path="C:\\Users\\hapalakila\\Downloads\\AI_Building\\hiring\\GenAI_Apps\\Image_to_text_ui_application\\images\\hr-aisolution_logo.jpg"
image_path="C:\\Users\\hapalakila\\Downloads\\AI_Building\\hiring\\GenAI_Apps\\HR_AISOLUTION_Interviewer_AI_Agent_Bot\\images\\hr-aisolution_logo.jpg"
image = Image.open(image_path)
st.set_page_config(page_title="HR-AISOLUTIONS-ChatGPT", page_icon=image, layout="wide")
st.sidebar.image(image, use_container_width=True,width='stretch')


################## Attachment in a chat Interface##########################
#st.title("Chat with File Attachments")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "files" in message:
            for file in message["files"]:
                st.image(file)

# Handle new user input
prompt = st.chat_input(
    "Say something and/or attach an CV, Resume or Image file", 
    accept_file=True,
    file_type=["jpg", "jpeg", "png"]
)

if prompt:
    # Add user message to chat history
    st.session_state.messages.append({
        "role": "user", 
        "content": prompt.text, 
        "files": prompt.files
    })
    
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt.text)
        for file in prompt.files:
            st.image(file)

    # Display assistant response
    with st.chat_message("assistant"):
        response = f"Echo: {prompt.text}"
        st.markdown(response)
        
    st.session_state.messages.append({"role": "assistant", "content": response})






###################################


# --- Interview Setup ---
st.title("🤖 AI Interview Assistant for hr-aisolutions")
st.write("Enter your desired job title and let the AI conduct a mock interview with you.")

# User input for the job title
job_title = st.text_input("Enter the job title (e.g., AI Architect, AI - DevOps, Software Engineer, Data Analyst):")

# Button to start the interview
if st.button("Start Interview"):
    if not job_title:
        st.error("Please enter a job title to begin.")
    else:
        # Clear previous chat history if starting a new interview
        st.session_state.messages = []
        
        # Define the initial system prompt to set the AI's role
        system_prompt = (
            f"You are an AI interviewer for a {job_title} position. "
            "Ask one interview question at a time. Do not provide answers or hints. "
            "After the candidate responds, ask the next question."
        )
        
        # Add the system prompt to the session state
        st.session_state.messages.append({"role": "system", "content": system_prompt})
        
        # Generate and display the first question
        with st.spinner("Generating the first question..."):
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=st.session_state.messages
            )
            ai_message = response.choices[0].message
            st.session_state.messages.append(ai_message)

# --- Chat Interface ---
# Display past messages from the chat history
if "messages" in st.session_state:
    for message in st.session_state.messages:
        if message["role"] != "system":  # Don't display the system prompt
            with st.chat_message(message["role"]):
                st.write(message["content"])

# User input for the chat
user_input = st.chat_input("Your answer")

if user_input:
    # Add user's message to chat history and display it
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)
    
    # Generate and display the AI's response
    with st.spinner("Thinking..."):
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=st.session_state.messages
        )
        ai_message = response.choices[0].message
        st.session_state.messages.append(ai_message)
        
        with st.chat_message("assistant"):
            st.write(ai_message.content)

