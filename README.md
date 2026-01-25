# 📚 AI Audiobook Generator

![Project Status](https://img.shields.io/badge/Status-Completed-success)
![Tech Stack](https://img.shields.io/badge/Stack-MERN%20%2B%20Python-blue)

## 🚀 About The Project

The **AI Audiobook Generator** is a Final Year MCA project designed to make knowledge accessible by converting static PDF documents into listening experiences.

Originally designed to leverage large language models (like VoxCPM), this production version utilizes **Neural Text-to-Speech** engines to provide instant, high-fidelity audio conversion with zero latency. It features a modern, responsive React frontend and a robust Flask backend.

### 🌟 Key Features

- **Instant Conversion:** Converts PDF text to audio in seconds.
- **Human-Like Voice:** Uses high-quality neural speech synthesis (Google TTS) for natural intonation.
- **PDF Parsing:** Intelligently extracts text from complex PDF layouts.
- **Playback Control:** Built-in audio player to listen immediately after conversion.
- **Downloadable:** Users can download the generated `.mp3` for offline listening.

---

## 🛠️ Tech Stack

### **Frontend**

- **React.js (Vite):** For a blazing fast and reactive user interface.
- **CSS3:** Custom styling for a clean, modern aesthetic.

### **Backend**

- **Python (Flask):** Handles API requests and file processing.
- **PyPDF2:** For extracting text streams from PDF documents.
- **gTTS (Google Text-to-Speech):** For neural voice generation.
- **CORS:** To securely manage client-server communication.

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### **1. Clone the Repository**

```bash
git clone [https://github.com/soypremshandilya/audiobook.git](https://github.com/soypremshandilya/audiobook.git)
cd audiobook
```

2. Backend Setup (Server)
   Navigate to the server folder and install dependencies.

Bash

cd server

# Create a virtual environment (Optional but recommended)

python -m venv venv

# Activate it:

# Windows: venv\Scripts\activate

# Mac/Linux: source venv/bin/activate

# Install required libraries

pip install Flask flask-cors pypdf gTTS
Run the Server:
Bash

python app.py
The server will start on http://127.0.0.1:5000

3. Frontend Setup (Client)
   Open a new terminal, navigate to the client folder, and start the UI.

Bash

cd client
npm install
npm run dev
The application will launch on http://localhost:5173
📖 How to Use
Open the web app in your browser.

Click "Upload PDF" and select any document from your computer.

Click the "Convert" button.

Wait for the process to finish (usually 2-5 seconds).

Use the audio player to listen or click the three dots to Download.

🔮 Future Enhancements
Custom Voice Cloning: Integrating models like VoxCPM or Coqui AI for voice cloning capabilities.

Multi-Language Support: Adding support for Hindi, Spanish, and French PDF conversion.

User Accounts: Saving user library history and favorite audiobooks.
👨‍💻 Author
Prem Shandilya MCA Final Year Student | AI/ML Specialization UPES, Dehradun

---

### **How to Push this to GitHub**

Since you just created this file locally, you need to send it to GitHub so it appears on your page.

1.  Open your terminal.
2.  Run these commands:
    ```bash
    git add README.md
    git commit -m "Added professional README"
    git push
    ```

Refresh your GitHub page, and it will look like a real, professional software project!🚀
