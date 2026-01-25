import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState("");
  const [audioUrl, setAudioUrl] = useState(null);
  const [textPreview, setTextPreview] = useState("");

  // Handle when you select a PDF file
  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setStatus("");
    setAudioUrl(null);
    setTextPreview("");
  };

  // Handle when you click the "Convert" button
  const handleSubmit = async () => {
    if (!file) {
      alert("Please select a PDF file first!");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);
    setStatus("Uploading and processing... (This may take 30-60 seconds)");

    try {
      // 1. Send file to Python Backend
      const response = await axios.post(
        "http://127.0.0.1:5000/convert",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        },
      );

      // 2. Handle Success
      setStatus("Conversion Successful!");

      // Show extracted text
      setTextPreview(response.data.text_preview);

      // Show Audio Player (This is the line that was commented out before)
      setAudioUrl(response.data.audio_url);
    } catch (error) {
      console.error(error);
      setStatus(
        "Error: " +
          (error.response?.data?.error || "Failed to connect to server"),
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h1>AI Audiobook Maker 🎧</h1>
      <p>Upload a PDF to convert it into a human-like voice.</p>

      <div className="upload-section">
        <input
          type="file"
          accept="application/pdf"
          onChange={handleFileChange}
        />

        <button onClick={handleSubmit} disabled={loading || !file}>
          {loading ? "Processing (AI is thinking)..." : "Convert to Audio"}
        </button>
      </div>

      {status && (
        <p>
          <strong>Status:</strong> {status}
        </p>
      )}

      {textPreview && (
        <div className="result-section">
          <h3>Extracted Text Preview:</h3>
          <p
            style={{
              background: "#f4f4f4",
              padding: "15px",
              borderRadius: "8px",
              fontStyle: "italic",
            }}
          >
            "{textPreview}..."
          </p>
        </div>
      )}

      {/* The Audio Player Section */}
      {audioUrl && (
        <div className="result-section">
          <h3 style={{ color: "green" }}>Your Audiobook is Ready!</h3>
          <audio controls src={audioUrl} style={{ width: "100%" }}></audio>
          <br />
          <br />
          <a href={audioUrl} download="audiobook.wav" className="download-btn">
            Download MP3/WAV
          </a>
        </div>
      )}
    </div>
  );
}

export default App;
