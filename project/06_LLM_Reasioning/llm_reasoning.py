import streamlit as st
from langchain_openai import ChatOpenAI # Or any other LLM library like Hugging Face Transformers

# Set your OpenAI API key (replace with actual key or use st.secrets)
openai_api_key = "YOUR_OPENAI_API_KEY"

st.title("LLM-Powered Reasoning App")

# Input for the user's prompt
user_prompt = st.text_area("Enter your query or request:", "Explain the concept of photosynthesis.")

# Button to trigger the reasoning process
if st.button("Get Explanation"):
    if not openai_api_key.startswith("sk-"):
        st.warning("Please enter a valid OpenAI API key in the code or st.secrets.")
    else:
        # Initialize the LLM
        llm = ChatOpenAI(temperature=0.7, api_key=openai_api_key)

        with st.spinner("Generating explanation..."):
            # Invoke the LLM with the user's prompt
            response = llm.invoke(user_prompt)

            # Display the LLM's response
            st.info(response.content)

st.markdown("---")
st.write("This app uses a Large Language Model to provide explanations and answer queries.")
