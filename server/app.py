from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from pypdf import PdfReader
from gtts import gTTS  # Google Text-to-Speech (High Quality Human Voice)

app = Flask(__name__)
CORS(app)

# SETUP PATHS
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIO_FOLDER = os.path.join(BASE_DIR, "generated_audio")

if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

print("--------------------------------------------------")
print(" PROJECT SAVER MODE: Google Neural Voice Active")
print(" Ready to convert PDFs instantly.")
print("--------------------------------------------------")

@app.route('/convert', methods=['POST'])
def convert_pdf_to_audio():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    try:
        # 1. READ PDF
        reader = PdfReader(file)
        full_text = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                full_text += text + " "
        
        # 2. CLEAN TEXT
        # We take a chunk of text so the demo is fast and responsive
        text_to_speak = full_text[:1000] 
        print(f"--> Reading text: {text_to_speak[:50]}...")

        if len(text_to_speak.strip()) == 0:
             return jsonify({"error": "PDF was empty or mostly images."}), 400

        # 3. GENERATE AUDIO (Google Voice)
        # lang='en' = English
        # tld='co.in' = Indian Accent (Optional: change to 'com' for US accent)
        tts = gTTS(text=text_to_speak, lang='en', tld='co.in', slow=False)
        
        filename = "audiobook.mp3"
        save_path = os.path.join(AUDIO_FOLDER, filename)
        tts.save(save_path)
        
        # 4. SEND RESPONSE
        audio_url = f"http://127.0.0.1:5000/audio/{filename}"

        return jsonify({
            "message": "Conversion Successful!", 
            "text_preview": text_to_speak,
            "audio_url": audio_url
        })

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/audio/<path:filename>')
def serve_audio(filename):
    return send_from_directory(AUDIO_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)