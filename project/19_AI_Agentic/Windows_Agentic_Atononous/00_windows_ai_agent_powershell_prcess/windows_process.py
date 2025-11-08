import streamlit as st
from crew_agents import create_deployment_task, create_troubleshooting_task, create_crew

st.set_page_config(page_title="Windows Multi-Agent Deployment Tool")

st.title("Windows Multi-Agent Deployment Tool")

st.markdown("""
This application uses a multi-agent system to handle Windows deployment and troubleshooting tasks.
Enter your request below and let the AI agents do the work.
""")

# User input for the task
user_input = st.text_area("Enter your deployment or troubleshooting request:")

if st.button("Run Agents"):
    if user_input:
        st.info("Agents are working on your request...")
        
        # Determine the task type based on keywords
        if any(keyword in user_input.lower() for keyword in ["install", "deploy", "software", "winget"]):
            task = create_deployment_task(user_input)
            st.session_state['task_type'] = 'deployment'
        elif any(keyword in user_input.lower() for keyword in ["troubleshoot", "fix", "network", "system", "command"]):
            task = create_troubleshooting_task(user_input)
            st.session_state['task_type'] = 'troubleshooting'
        else:
            st.warning("Could not determine the task type. Please be more specific.")
            task = None

        if task:
            try:
                # Create and run the crew
                crew = create_crew([task])
                result = crew.kickoff()

                # Display the result in Streamlit
                st.subheader(f"Results for {st.session_state.get('task_type', 'your task')}")
                st.write(result)
                st.success("Task completed successfully!")
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter a request.")
