from flask import Flask, request, render_template, jsonify
import os
import numpy as np
from scipy.io import wavfile
from pocketsphinx import AudioFile

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    audio = request.files["audioFile"]
    search_words = request.form["searchWords"].split()
    uploads_dir = os.path.join(app.root_path, "uploads")
    os.makedirs(uploads_dir, exist_ok=True)
    filepath = os.path.join(uploads_dir, audio.filename)
    audio.save(filepath)

    results = []
    for word in search_words:
        config = {
            'audio_file': filepath,
            'keyphrase': word,
            'kws_threshold': 1e-20
        }
        audio_obj = AudioFile(**config)
        for phrase in audio_obj:
            results.append({
                "word": word,
                "start": phrase.start_frame / 100.0,
                "end": phrase.end_frame / 100.0
            })

    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)
