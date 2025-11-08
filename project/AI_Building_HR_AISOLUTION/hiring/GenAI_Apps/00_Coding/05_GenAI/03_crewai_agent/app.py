import streamlit as st
import os
from dotenv import load_dotenv
from research_crew import create_research_crew

# Load environment variables
load_dotenv()

st.title("CrewAI Research Agent")
st.caption("Ask our AI analyst to research a topic and generate a report.")

# Get the topic from the user
topic = st.text_input("Enter the topic you want to research:")

if st.button("Start Research"):
    if not topic:
        st.error("Please enter a research topic.")
    else:
        st.info("Starting the research crew...")
        
        # Initialize the Crew
        research_crew = create_research_crew(topic)
        
        # Run the Crew
        try:
            with st.spinner("Crew is at work..."):
                result = research_crew.kickoff()
            st.success("Research complete!")
            st.markdown(result)
        except Exception as e:
            st.error(f"An error occurred: {e}")
            
# Optional: Display API key status (without showing the key)
if os.getenv("OPENAI_API_KEY"):
    st.sidebar.success("API key loaded successfully.")
else:
    st.sidebar.warning("API key not found. Please add it to your .env file.")
