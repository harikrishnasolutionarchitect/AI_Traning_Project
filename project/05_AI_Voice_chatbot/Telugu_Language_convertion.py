import os
from dotenv import load_dotenv
from openai import OpenAI
import streamlit as st

load_dotenv()

api_key = os.getenv('OPENAI_API_KEY')

client = OpenAI()

# st.logo(
#   "logo.png",
#   size="medium",
#   link="https://platform.openai.com/docs",
# )

#st.title("HR-AISOLUTION E-COMMERCE BUSINESS - AI ASSISTANCE VOICE BOT- ")

#st.title("HR-AISOLUTION E-COMMERCE BUSINESS - AI ASSISTANCE VOICE BOT- Voice Bot AI Implementation -- Telugu Language Voice Bot Implementation By Uday from AKP - On 29/09/2025")
#st.title("********  DELOITTE - North stages - MUMBAI, PUNE JAAM NAGAR, GUJARAT, DELHI, KOLKATHA, JAMMU,   ****** E-COMMERCE BUSINESS - AI ASSISTANCE VOICE BOT- Voice Bot AI Implementation -- Telugu Language Voice Bot Implementation By Uday from AKP - On 29/09/2025")
st.title("********  DELOITTE - SOUTH stages - AP, TELENGANA, BANG, KERALA, CHENNAI,  ****** E-COMMERCE BUSINESS - AI ASSISTANCE VOICE BOT- Voice Bot AI Implementation -- Telugu Language Voice Bot Implementation By Uday from AKP - On 29/09/2025")


audio_value = st.audio_input("HR-AISOLUTION : HOW CAN WE HELP YOU FOR YOUR BUSINESS... Please share your Business Requirement with us..???")

if audio_value:
  transcript = client.audio.transcriptions.create(
    model="whisper-1",
    file = audio_value
  )

  transcript_text = transcript.text
  st.write(transcript_text)


  txt_file = "transcription.txt"

  # Initialize session state for download confirmation
  if "downloaded" not in st.session_state:
        st.session_state.downloaded = False

    # Download button
  if st.download_button(
       label="Download Transcription",
       file_name="transcription.txt",data=transcript_text,
  ):
       st.session_state.downloaded = True

    # Show success message after download
  if st.session_state.downloaded:
        st.success("Transcription file downloaded successfully!")



st.header("Translation with Whisper", divider="gray")

audio_translate = st.audio_input("record a voice message to translate")

if audio_translate:
  translate = client.audio.translations.create(
    model="whisper-1",
    file=audio_translate
  )

  st.write(translate.text)