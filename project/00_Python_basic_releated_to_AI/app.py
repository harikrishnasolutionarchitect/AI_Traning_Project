# app.py
from flask import Flask, render_template, Response
from conceptual_tools import generate_realistic_image, generate_anime_image
import time
import json

app = Flask(__name__)

@app.route('/')
def index():
    # Serves the HTML page that will display the images [1.5.2]
    return render_template('index.html')

@app.route('/generate_stream')
def generate_stream():
    def event_stream():
        prompt = "a majestic lion in a futuristic city"

        # --- Agent 1: Realistic Image ---
        realistic_url = generate_realistic_image(prompt)
        yield f"data: {json.dumps({'url': realistic_url})}\n\n"
        time.sleep(1) # Simulate delay

        # --- Agent 2: Anime Image ---
        anime_url = generate_anime_image(prompt)
        yield f"data: {json.dumps({'url': anime_url})}\n\n"

    # Use Server-Sent Events (SSE) to stream data
    return Response(event_stream(), mimetype='text/event-stream')

if __name__ == '__main__':
    app.run(debug=True)
