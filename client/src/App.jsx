import React, { useState } from "react";
import axios from "axios";

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [audioUrl, setAudioUrl] = useState("");

  // UPDATE THIS URL TO YOUR LIVE RENDER BACKEND URL
  const BACKEND_URL = "https://audiobook-api.onrender.com";

  const handleConvert = async () => {
    if (!file) return alert("Please upload a PDF");

    setLoading(true);
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post(`${BACKEND_URL}/convert`, formData);
      setAudioUrl(response.data.audio_url);
    } catch (error) {
      console.error("Error connecting to server:", error);
      alert("Failed to connect to the server. Make sure the backend is live.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ textAlign: "center", padding: "50px" }}>
      <h1>AI Audiobook Maker</h1>
      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
        accept=".pdf"
      />
      <button onClick={handleConvert} disabled={loading}>
        {loading ? "Converting..." : "Convert to Audio"}
      </button>

      {audioUrl && (
        <div style={{ marginTop: "20px" }}>
          <a href={audioUrl} download>
            <button
              style={{
                padding: "10px 20px",
                backgroundColor: "#28a745",
                color: "white",
                border: "none",
                borderRadius: "5px",
                cursor: "pointer",
              }}
            >
              Download MP3
            </button>
          </a>
        </div>
      )}
      <p style={{ marginTop: "20px", fontSize: "12px", color: "#666" }}>
        Developed by Prem Shandyila
      </p>
    </div>
  );
}

export default App;
