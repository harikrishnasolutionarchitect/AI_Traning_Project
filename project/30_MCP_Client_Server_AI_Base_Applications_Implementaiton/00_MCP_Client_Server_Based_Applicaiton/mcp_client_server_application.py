import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

def initialize_page():
    """Initialize the Streamlit page configuration and layout"""
    st.set_page_config(
        page_icon="🤖", # A robot emoji as the page icon
        layout="centered" # Center the content on the page
    )
    st.title("Streamlit MCP Client") # Set the main title of the app

    # Return a column object which can be used to place widgets
    return st.columns(1)[0]

def get_user_input(column):
    """Handle transcript input methods and return the transcript text"""

    user_text = column.text_area(
        "Please enter the topics you’re interested in:",
        height=100,
        placeholder="Type it here..."
    )

    return user_text

def create_mcp_server_dropdown():
    # Define a list of MCP servers with their labels and URLs
    mcp_servers = {
        "deepwiki": "https://mcp.deepwiki.com/mcp",
        "huggingface": "https://huggingface.co/mcp"
        #"huggingface": "https://huggingface.co/hr-aisolutions"
    }

    # Create a radio button for selecting the MCP server
    selected_server = st.radio(
        "Select MCP Server",
        options=list(mcp_servers.keys()), 
        help="Choose the MCP server you want to connect to"
    )

    # Get the URL corresponding to the selected server
    server_url = mcp_servers[selected_server]

    return selected_server, server_url

load_dotenv()  ### Remove API-Key for Billing Issue  --  if you want need to add your own API-Key, please uncomment this line.
HF_API_KEY = os.getenv('HF_API_KEY') 

def generate_response(user_text, selected_server, server_url):
    """Generate response using OpenAI client and MCP tools"""
    client = OpenAI() 

    try:
        mcp_tool = {
            "type": "mcp",
            "server_label": selected_server, 
            "server_url": server_url,      
            "require_approval": "never",   
        }

        if selected_server == 'huggingface':
            if HF_API_KEY:
                mcp_tool["headers"] = {"Authorization": f"Bearer {HF_API_KEY}"}
            else:
                st.warning("Hugging Face API Key not found in .env. Some functionalities might be limited.")
            prompt_text = f"List some resources relevant to this topic: {user_text}?"
        else:
            prompt_text = f"Summarize codebase contents relevant to this topic: {user_text}?"

        response = client.responses.create(
            model="gpt-3.5-turbo",  # fine-tuning model can be used here
            #model_1="GPT_Beta_6.0_Version",  # fine-tuning model can be used here
            tools=[mcp_tool],      
            input=prompt_text
        )

        st.info(
            f"""
            **Response:**
            {response.output_text}
            """
        )
        return response

    except Exception as e:
        st.error(f"Error generating response: {str(e)}") 
        return None
def main():
    # 1. Initialize the page layout
    main_column = initialize_page()

    # 2. Get user input for the topic
    user_text = get_user_input(main_column)

    # 3. Allow user to select the MCP server
    with main_column: # Place the radio buttons within the main column
        selected_server, server_url = create_mcp_server_dropdown()

    # 4. Add a button to trigger the response generation
    if st.button("Generate Response", key="generate_button"):
        if user_text:
            with st.spinner("Generating response..."): 
                generate_response(user_text, selected_server, server_url)
        else:
            st.warning("Please enter a topic first.")
if __name__ == "__main__":
    main()