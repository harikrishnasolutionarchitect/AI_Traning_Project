import streamlit as st
import os

st.title("AI Banking Application -By PALAKILA HARIKRISHNA")
st.sidebar.header("Navigation")

option = st.sidebar.selectbox(
    "Choose an action",
    ["Home", "Account Info", "Transfer Funds", "Support", "hr-aichatGPT","AI Agent","AI Agent with Vision","AI Agent with Vision and Speech","AI Agent with Vision, Speech and Memory","AI Agent with Vision, Speech, Memory and Web Access","AI Agent with Vision, Speech, Memory, Web Access and Code Execution","AI Agent with Vision, Speech, Memory, Web Access, Code Execution and File Handling","AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling and Advanced Reasoning","AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning and Personalization","AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization and Emotional Intelligence","AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence and Ethical Decision Making","AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence, Ethical Decision Making and Creativity","AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence, Ethical Decision Making, Creativity and Collaboration","AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence, Ethical Decision Making, Creativity, Collaboration and Continuous Learning","AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence, Ethical Decision Making", "AI Agent with Vision", "AI Agent with Vision and Speech", "AI Agent with Vision and Speech and Memory", "AI Agent with Vision and Speech and Memory and Web Access", "AI Agent with Vision and Speech and Memory and Web Access and Code Execution", "AI Agent with Vision and Speech and Memory and Web Access and Code Execution and File Handling", "AI Agent with Vision and Speech and Memory and Web Access and Code Execution and File Handling and Advanced Reasoning", "AI Agent with Vision and Speech and Memory and Web Access and Code Execution and File Handling and Advanced Reasoning and Personalization", "AI Agent with Vision and Speech and Memory and Web Access and Code Execution and File Handling and Advanced Reasoning and Personalization and Emotional Intelligence", "AI Agent with Vision and Speech and Memory and Web Access and Code Execution and File Handling and Advanced Reasoning and Personalization and Emotional Intelligence and Ethical Decision Making", "AI Agent with Vision and Speech and Memory and Web Access and Code Execution and File Handling and Advanced Reasoning and Personalization and Emotional Intelligenceand Ethical Decision Makingand Creativity", "AI Agent with Visionand Speechand Memoryand Web Accessand Code Executionand File Handlingand Advanced Reasoningand Personalizationand Emotional Intelligenceand Ethical Decision Makingand Creativityand Collaboration","AI Agent with Visionand Speechand Memoryand Web Accessand Code Executionand File Handlingand Advanced Reasoningand Personalizationand Emotional Intelligenceand Ethical Decision Makingand Creativityand Collaborationand Continuous Learning","AI Agent with Vision and Speech and Memory and Web Access and Code Execution and File Handling and Advanced Reasoning and Personalization and Emotional Intelligence and Ethical Decision Making and Creativity and Collaboration and Continuous Learning"]
)

if option == "Home":
    st.write("Welcome to the AI Banking Application! - HR-AISOLUTIONS")
elif option == "Account Info":
    st.write("Account Information will be displayed here.")
elif option == "Transfer Funds":
    st.write("Transfer Funds functionality coming soon.")
elif option == "Support":
    st.write("Contact support at ai-agent@hr-aisolutions.com")
elif option == "hr-aichatGPT":
    st.write("Welcome to hr-aichatGPT - By HR-AISOLUTIONS")
elif option == "AI Agent":
    st.write("Welcome to AI Agent - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision":
    st.write("Welcome to AI Agent with Vision - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision and Speech":
    st.write("Welcome to AI Agent with Vision and Speech - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech and Memory":
    st.write("Welcome to AI Agent with Vision, Speech and Memory - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech and Memory and Web Access":
    st.write("Welcome to AI Agent with Vision, Speech and Memory and Web Access - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech, Memory and Web Access and Code Execution":
    st.write("Welcome to AI Agent with Vision, Speech, Memory and Web Access and Code Execution - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech, Memory, Web Access and Code Execution and File Handling":
    st.write("Welcome to AI Agent with Vision, Speech, Memory, Web Access and Code Execution and File Handling - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech, Memory, Web Access, Code Execution and File Handling and Advanced Reasoning":
    st.write("Welcome to AI Agent with Vision, Speech, Memory, Web Access, Code Execution and File Handling and Advanced Reasoning - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling and Advanced Reasoning and Personalization":
    st.write("Welcome to AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling and Advanced Reasoning and Personalization - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning and Personalization and Emotional Intelligence":
    st.write("Welcome to AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning and Personalization and Emotional Intelligence - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization and Emotional Intelligence and Ethical Decision Making":
    st.write("Welcome to AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization and Emotional Intelligence and Ethical Decision Making - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence and Ethical Decision Making and Creativity":
    st.write("Welcome to AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence and Ethical Decision Making and Creativity - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence, Ethical Decision Making and Creativity and Collaboration":
    st.write("Welcome to AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence, Ethical Decision Making and Creativity and Collaboration - By HR-AISOLUTIONS")
elif option == "AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence, Ethical Decision Making, Creativity and Collaboration and Continuous Learning":
    st.write("Welcome to AI Agent with Vision, Speech, Memory, Web Access, Code Execution, File Handling, Advanced Reasoning, Personalization, Emotional Intelligence, Ethical Decision Making, Creativity and Collaboration and Continuous Learning - By HR-AISOLUTIONS")



st.sidebar.markdown("---")
st.sidebar.write("Copy-Writes by HR-AISOLUTIONS")