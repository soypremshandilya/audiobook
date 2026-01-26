import React, { useState } from "react";
import axios from "axios";
import "./App.css"; // This ensures your beautiful CSS is applied

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [audioUrl, setAudioUrl] = useState("");
  const [error, setError] = useState("");

  // Use your live Render Backend URL
  const BACKEND_URL = "https://audiobook-api.onrender.com";

  const handleConvert = async () => {
    if (!file) return;

    setLoading(true);
    setError("");
    setAudioUrl("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post(`${BACKEND_URL}/convert`, formData);
      if (response.data.audio_url) {
        setAudioUrl(response.data.audio_url);
      }
    } catch (err) {
      console.error("Connection Error:", err);
      setError(
        "Failed to connect to the server. Please check if the backend is live.",
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      {/* HEADER SECTION */}
      <header className="header-section">
        <p className="made-by">Final Year Project</p>
        <h1 className="main-title">AI Audiobook Maker</h1>
      </header>

      {/* CARD DESIGN */}
      <main className="card">
        <p className="instruction">
          Upload your PDF to generate a high-quality audiobook.
        </p>

        <input
          type="file"
          className="file-input"
          onChange={(e) => setFile(e.target.files[0])}
          accept=".pdf"
        />

        <button
          className="convert-btn"
          onClick={handleConvert}
          disabled={loading || !file}
        >
          {loading ? "Processing AI Voice..." : "Convert to Audio"}
        </button>

        {/* ERROR MESSAGE */}
        {error && <div className="error-msg">{error}</div>}

        {/* RESULT SECTION */}
        {audioUrl && (
          <section className="result-section">
            <p style={{ color: "#28a745", fontWeight: "bold" }}>
              Success! Audio Generated.
            </p>

            <audio controls className="audio-player" src={audioUrl}>
              Your browser does not support the audio element.
            </audio>

            <div style={{ marginTop: "15px" }}>
              <a href={audioUrl} className="download-link" download>
                Download MP3
              </a>
            </div>
          </section>
        )}

        <footer style={{ marginTop: "40px", fontSize: "13px", color: "#888" }}>
          Developed by <strong>Prem Shandyila</strong>
        </footer>
      </main>
    </div>
  );
}

export default App;
