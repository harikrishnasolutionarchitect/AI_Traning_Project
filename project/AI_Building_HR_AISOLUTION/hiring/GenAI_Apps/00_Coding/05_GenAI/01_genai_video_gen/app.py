import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

# Set up your D-ID API key and endpoint
DID_API_KEY = os.getenv("API_KEY_DID")
DID_API_URL = "https://api.d-id.com/talks"

st.title("Generate Avatar Video with GenAI")

# User input for the video script
text_input = st.text_area("Enter your script here:", "Hello, this is an AI-generated video.")

# Avatar selection
avatar_options = {"Male": "male_avatar_id", "Female": "female_avatar_id"}
selected_avatar = st.selectbox("Choose an avatar:", list(avatar_options.keys()))

# Button to trigger video generation
if st.button("Generate Video"):
    if not DID_API_KEY:
        st.error("D-ID API key not found. Please set it in your .env file.")
    elif not text_input:
        st.error("Please enter a script to generate the video.")
    else:
        with st.spinner("Generating video... This may take a moment."):
            headers = {
                "Authorization": f"Basic {DID_API_KEY}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "script": {
                    "type": "text",
                    "provider": { "type": "microsoft", "voice_id": "en-US-JennyNeural" }, # Example TTS voice
                    "ssml": False,
                    "input": text_input
                },
                "source_url": f"https://d-id-avatars.s3.amazonaws.com/{avatar_options[selected_avatar]}/image.png"
            }
            
            # Request video generation from D-ID API
            try:
                response = requests.post(DID_API_URL, headers=headers, json=payload)
                response.raise_for_status() # Raise an exception for bad status codes
                
                response_data = response.json()
                video_id = response_data.get("id")
                
                # Poll the API for the video status until it is ready
                if video_id:
                    video_ready = False
                    while not video_ready:
                        status_url = f"{DID_API_URL}/{video_id}"
                        status_response = requests.get(status_url, headers=headers)
                        status_data = status_response.json()
                        
                        if status_data.get("status") == "done":
                            video_url = status_data.get("result_url")
                            if video_url:
                                st.success("Video generated successfully!")
                                st.video(video_url)
                            else:
                                st.error("Video URL not found in the response.")
                            video_ready = True
                        elif status_data.get("status") == "error":
                            st.error(f"Video generation failed: {status_data.get('error')}")
                            video_ready = True
                        else:
                            # Wait and poll again
                            st.info("Waiting for video generation to complete...")
                            st.empty() # Clear the previous info message
                            # In a real app, you would use a proper polling mechanism with delays
                            
            except requests.exceptions.RequestException as e:
                st.error(f"Error communicating with D-ID API: {e}")

