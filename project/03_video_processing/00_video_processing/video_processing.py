import cv2
import av
from streamlit_webrtc import webrtc_streamer, VideoTransformerBase

class VideoProcessor(VideoTransformerBase):
    def __init__(self):
        self.canny_threshold1 = 100
        self.canny_threshold2 = 200

    def recv(self, frame: av.VideoFrame) -> av.VideoFrame:
        img = frame.to_ndarray(format="bgr24")
        img = cv2.cvtColor(cv2.Canny(img, self.canny_threshold1, self.canny_threshold2), cv2.COLOR_GRAY2BGR)
        return av.VideoFrame.from_ndarray(img, format="bgr24")

# The Streamlit application
import streamlit as st

st.title("Real-time Video Processing with OpenCV")
webrtc_streamer(key="example", video_processor_factory=VideoProcessor)
