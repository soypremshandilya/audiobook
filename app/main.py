from __future__ import annotations

import uuid
from pathlib import Path
from typing import List

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .utils.pdf_utils import extract_text_from_pdf
from .utils.tts_utils import synthesize_speech_chunks
from .utils.audio_utils import assemble_audio_output
from .utils.summary_utils import summarize_text


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
UPLOADS_DIR = DATA_DIR / "uploads"
OUTPUTS_DIR = DATA_DIR / "outputs"
STATIC_DIR = BASE_DIR / "static"

for directory in [DATA_DIR, UPLOADS_DIR, OUTPUTS_DIR, STATIC_DIR]:
    directory.mkdir(parents=True, exist_ok=True)


app = FastAPI(title="Audiobook Maker")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
app.mount("/outputs", StaticFiles(directory=str(OUTPUTS_DIR)), name="outputs")


@app.get("/")
def root() -> HTMLResponse:
    index_file = STATIC_DIR / "index.html"
    if not index_file.exists():
        raise HTTPException(status_code=500, detail="Frontend not found")
    return HTMLResponse(index_file.read_text(encoding="utf-8"))


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/api/process")
async def process_pdf(file: UploadFile = File(...)) -> JSONResponse:
    if file.content_type not in {"application/pdf", "application/x-pdf", "application/acrobat"} and not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file")

    unique_id = uuid.uuid4().hex[:10]
    pdf_path = UPLOADS_DIR / f"upload_{unique_id}.pdf"

    try:
        with pdf_path.open("wb") as f:
            f.write(await file.read())
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"Failed to save uploaded file: {exc}")

    text: str = extract_text_from_pdf(str(pdf_path))
    if not text or len(text.strip()) < 20:
        raise HTTPException(status_code=422, detail="Could not extract text from this PDF")

    tts_output_dir = OUTPUTS_DIR / f"tts_{unique_id}"
    tts_output_dir.mkdir(parents=True, exist_ok=True)

    try:
        chunk_files: List[Path] = synthesize_speech_chunks(text=text, output_dir=str(tts_output_dir))
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"TTS failed: {exc}")

    if not chunk_files:
        raise HTTPException(status_code=500, detail="TTS produced no audio")

    try:
        output_path, kind = assemble_audio_output(chunk_files=chunk_files, outputs_dir=str(OUTPUTS_DIR), stem=f"audiobook_{unique_id}")
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"Audio assembly failed: {exc}")

    try:
        summary: str = summarize_text(text, max_sentences=10)
    except Exception as exc:  # noqa: BLE001
        summary = f"Summarization failed: {exc}"

    summary_path = OUTPUTS_DIR / f"summary_{unique_id}.txt"
    summary_path.write_text(summary, encoding="utf-8")

    public_output = f"/outputs/{output_path.name}"
    public_summary = f"/outputs/{summary_path.name}"

    return JSONResponse(
        {
            "id": unique_id,
            "audio_url": public_output,
            "audio_kind": kind,
            "summary_url": public_summary,
            "summary_text": summary,
        }
    )