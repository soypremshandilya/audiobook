import React, { useState } from "react";
import axios from "axios";

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [audioUrl, setAudioUrl] = useState("");

  // Replace this with your actual Render URL
  const BACKEND_URL = "https://audiobook-api.onrender.com";

  const handleConvert = async () => {
    if (!file) return alert("Please upload a PDF");

    setLoading(true);
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post(`${BACKEND_URL}/convert`, formData);
      if (response.data.audio_url) {
        setAudioUrl(response.data.audio_url);
      }
    } catch (error) {
      console.error("Error connecting to server:", error);
      alert(
        "Failed to connect to the server. Please check your internet or if the server is live.",
      );
    } finally {
      setLoading(false);
    }
  };

  // --- Inline Styles for Quick Layout ---
  const containerStyle = {
    display: "flex",
    flexDirection: "column",
    alignItems: "center",
    justifyContent: "center",
    minHeight: "100vh",
    fontFamily: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
    backgroundColor: "#f8f9fa",
    padding: "20px",
    textAlign: "center",
  };

  const cardStyle = {
    backgroundColor: "#fff",
    padding: "40px",
    borderRadius: "12px",
    boxShadow: "0 4px 20px rgba(0,0,0,0.1)",
    maxWidth: "500px",
    width: "100%",
  };

  const buttonStyle = {
    padding: "12px 24px",
    fontSize: "16px",
    backgroundColor: loading ? "#6c757d" : "#007bff",
    color: "white",
    border: "none",
    borderRadius: "6px",
    cursor: loading ? "not-allowed" : "pointer",
    marginTop: "20px",
    transition: "background-color 0.3s",
  };

  return (
    <div style={containerStyle}>
      <div style={cardStyle}>
        <h1 style={{ color: "#333", marginBottom: "10px" }}>
          AI Audiobook Maker
        </h1>
        <p style={{ color: "#666", marginBottom: "30px" }}>
          Convert your PDF files to high-quality audio instantly.
        </p>

        <div style={{ marginBottom: "20px" }}>
          <input
            type="file"
            onChange={(e) => setFile(e.target.files[0])}
            accept=".pdf"
            style={{ display: "block", margin: "0 auto" }}
          />
        </div>

        <button onClick={handleConvert} disabled={loading} style={buttonStyle}>
          {loading ? "Converting..." : "Convert to Audio"}
        </button>

        {audioUrl && (
          <div
            style={{
              marginTop: "30px",
              borderTop: "1px solid #eee",
              paddingTop: "20px",
            }}
          >
            <p style={{ color: "#28a745", fontWeight: "bold" }}>
              Success! Your audio is ready.
            </p>
            <a href={audioUrl} download>
              <button
                style={{
                  ...buttonStyle,
                  backgroundColor: "#28a745",
                  marginTop: "10px",
                }}
              >
                Download MP3
              </button>
            </a>
          </div>
        )}

        <footer style={{ marginTop: "40px", fontSize: "13px", color: "#888" }}>
          Developed by <strong>Prem Shandyila</strong>
        </footer>
      </div>
    </div>
  );
}

export default App;
