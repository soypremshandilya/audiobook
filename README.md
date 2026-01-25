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
