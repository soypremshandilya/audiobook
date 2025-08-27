## Audiobook Maker (FastAPI)

A Python-based audiobook maker that:
- Accepts PDF uploads
- Extracts text
- Converts text to speech (gTTS by default, with safe fallbacks)
- Optionally concatenates into a single MP3 (or provides a ZIP fallback)
- Summarizes the content using AI (OpenAI if configured, Sumy fallback)
- Provides a simple frontend for uploading and downloading results

### Quickstart

1. Create and activate a virtual environment (optional):
```bash
python3 -m venv .venv && source .venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Configure OpenAI for higher-quality summaries:
- Set environment variable `OPENAI_API_KEY`.

4. Run the server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

5. Open the UI:
- Navigate to `http://localhost:8000` and upload a PDF.

### Outputs
- Generated files are written under `app/data/outputs/`.
- If ffmpeg is available, a single MP3 is produced. Otherwise, a ZIP with MP3 chunks is returned.

### Notes
- Large PDFs are chunked for TTS stability.
- Summarization defaults to an extractive method if OpenAI is not configured.
