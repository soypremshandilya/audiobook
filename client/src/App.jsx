import { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [audioUrl, setAudioUrl] = useState(null);
  const [error, setError] = useState("");

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setError("");
    setAudioUrl(null);
  };

  const handleConvert = async () => {
    if (!file) {
      setError("Please select a PDF file first.");
      return;
    }

    setLoading(true);
    setError("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      // Connect to your Flask Server
      const response = await fetch(
        "https://audiobook-api.onrender.com/convert",
        {
          method: "POST",
          body: formData,
        },
      );

      const data = await response.json();

      if (response.ok) {
        setAudioUrl(data.audio_url);
      } else {
        setError(data.error || "Conversion failed.");
      }
    } catch (err) {
      setError("Failed to connect to the server. Is it running?");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      {/* --- NEW HEADER SECTION --- */}
      <header className="header-section">
        <p className="made-by">Made by Prem Shandilya</p>
        <h1 className="main-title">AI Audiobook Generator</h1>
      </header>
      {/* -------------------------- */}

      <div className="card">
        <p className="instruction">
          Upload a PDF to convert it into a human-sounding audiobook.
        </p>

        <input
          type="file"
          accept=".pdf"
          onChange={handleFileChange}
          className="file-input"
        />

        <button
          onClick={handleConvert}
          disabled={loading}
          className="convert-btn"
        >
          {loading ? "Generating Audio..." : "Convert to Audio"}
        </button>

        {error && <p className="error-msg">{error}</p>}

        {audioUrl && (
          <div className="result-section">
            <h3>🎧 Your Audiobook is Ready!</h3>
            <audio controls src={audioUrl} className="audio-player"></audio>
            <br />
            <a
              href={audioUrl}
              download="audiobook.mp3"
              className="download-link"
            >
              Download MP3
            </a>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
