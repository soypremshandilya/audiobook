import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import PyPDF2 
from gtts import gTTS

app = Flask(__name__)

# Allow all origins so your phone and PC can both connect to the Render API
CORS(app, resources={r"/*": {"origins": "*"}})

# Folder Configuration
UPLOAD_FOLDER = 'uploads'
AUDIO_FOLDER = 'generated_audio'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['AUDIO_FOLDER'] = AUDIO_FOLDER

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(AUDIO_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() == 'pdf'

@app.route('/')
def health_check():
    return "Backend is Live!", 200

@app.route('/convert', methods=['POST'])
def convert_pdf():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(pdf_path)
        
        # Extract Text
        text = ""
        reader = PyPDF2.PdfReader(pdf_path)
        for page in reader.pages:
            text += page.extract_text() or ""
        
        if not text.strip():
            return jsonify({'error': 'PDF is empty or unreadable'}), 400

        # Generate Audio
        audio_filename = filename.replace('.pdf', '.mp3')
        audio_path = os.path.join(app.config['AUDIO_FOLDER'], audio_filename)
        tts = gTTS(text=text[:5000], lang='en') # Limit to 5000 chars for speed
        tts.save(audio_path)
        
        # Build the URL (Force HTTPS for Render)
        base_url = request.host_url.replace("http://", "https://")
        audio_url = f"{base_url}audio/{audio_filename}"
        
        return jsonify({'audio_url': audio_url}), 200

    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/audio/<path:filename>')
def serve_audio(filename):
    return send_from_directory(app.config['AUDIO_FOLDER'], filename, as_attachment=True)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)