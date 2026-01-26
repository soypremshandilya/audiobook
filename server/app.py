import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import PyPDF2
from gtts import gTTS

app = Flask(__name__)

# --- CRITICAL FIX: ENABLE CORS ---
# This tells the server: "It's okay to accept requests from any website"
CORS(app, resources={r"/*": {"origins": "*"}})
# ---------------------------------

# Configuration
UPLOAD_FOLDER = 'uploads'
AUDIO_FOLDER = 'generated_audio'
ALLOWED_EXTENSIONS = {'pdf'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['AUDIO_FOLDER'] = AUDIO_FOLDER

# Create folders if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(AUDIO_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def clean_text(text):
    """Removes extra whitespace and newlines for smoother audio."""
    return " ".join(text.split())

@app.route('/')
def home():
    return "Audiobook API is running!"

@app.route('/convert', methods=['POST'])
def convert_pdf_to_audio():
    # 1. Check if file is present
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        try:
            # 2. Save the PDF securely
            filename = secure_filename(file.filename)
            pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(pdf_path)
            
            # 3. Extract Text from PDF
            text_content = ""
            with open(pdf_path, 'rb') as pdf_file:
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                for page in pdf_reader.pages:
                    extracted = page.extract_text()
                    if extracted:
                        text_content += extracted + " "
            
            # Clean the text
            clean_content = clean_text(text_content)
            
            if not clean_content.strip():
                return jsonify({'error': 'Could not extract text from this PDF.'}), 400

            # 4. Convert Text to Audio (Google TTS)
            # Using a fixed name ensures we don't fill up the server with infinite files
            audio_filename = f"{os.path.splitext(filename)[0]}.mp3"
            audio_path = os.path.join(app.config['AUDIO_FOLDER'], audio_filename)
            
            tts = gTTS(text=clean_content, lang='en')
            tts.save(audio_path)
            
            # 5. Return the URL to the frontend
            # This logic constructs the full URL dynamically
            base_url = request.host_url  # e.g., https://your-app.onrender.com/
            audio_url = f"{base_url}audio/{audio_filename}"
            
            return jsonify({
                'message': 'Conversion successful!', 
                'audio_url': audio_url
            }), 200

        except Exception as e:
            print(f"Error: {str(e)}")
            return jsonify({'error': str(e)}), 500
    
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/audio/<path:filename>')
def serve_audio(filename):
    # 'as_attachment=True' forces the browser to download instead of playing
    return send_from_directory(app.config['AUDIO_FOLDER'], filename, as_attachment=True)

if __name__ == '__main__':
    # Use port defined by environment variable or default to 5000
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)