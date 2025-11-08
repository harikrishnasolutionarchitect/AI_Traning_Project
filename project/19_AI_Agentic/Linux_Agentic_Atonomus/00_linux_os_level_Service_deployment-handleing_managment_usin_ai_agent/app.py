import streamlit as st
#from crew import create_crew
import os
#from dotenv import load_dotenv

#load_dotenv()

st.title("Multi-Agent Blog Post Generator")
st.markdown("Enter a topic below and a team of AI agents will research and write a blog post.")

topic_input = st.text_input("Enter a blog post topic:", "The future of AI in content creation")

if st.button("Generate Blog Post"):
    if topic_input:
        with st.spinner("Agents are working..."):
            try:
                ai_crew = create_crew(topic_input)
                result = ai_crew.kickoff()
                st.subheader("Generated Blog Post")
                st.markdown(result)
                st.success("Task completed!")
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter a topic.")
