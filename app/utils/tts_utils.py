from __future__ import annotations

import time
from pathlib import Path
from typing import List

from gtts import gTTS


def _split_text_into_chunks(text: str, max_chars: int = 1800) -> List[str]:
    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
    chunks: List[str] = []
    current: List[str] = []
    current_len = 0
    for para in paragraphs:
        if current_len + len(para) + 1 <= max_chars:
            current.append(para)
            current_len += len(para) + 1
        else:
            if current:
                chunks.append("\n".join(current))
            while len(para) > max_chars:
                chunks.append(para[:max_chars])
                para = para[max_chars:]
            current = [para]
            current_len = len(para)
    if current:
        chunks.append("\n".join(current))
    return chunks


def _synthesize_with_gtts(chunk: str, out_path: Path, lang: str) -> None:
    tts = gTTS(text=chunk, lang=lang)
    tts.save(str(out_path))


def _synthesize_with_pyttsx3(chunk: str, out_path: Path) -> None:
    try:
        import pyttsx3  # type: ignore
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError("pyttsx3 not installed for offline TTS fallback") from exc
    engine = pyttsx3.init()
    engine.save_to_file(chunk, str(out_path))
    engine.runAndWait()


def synthesize_speech_chunks(text: str, output_dir: str, lang: str = "en") -> List[Path]:
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    chunks = _split_text_into_chunks(text)
    chunk_paths: List[Path] = []

    use_gtts = True

    for index, chunk in enumerate(chunks, start=1):
        time.sleep(0.1)
        if use_gtts:
            try:
                out_path = out_dir / f"chunk_{index:04d}.mp3"
                _synthesize_with_gtts(chunk, out_path, lang)
                chunk_paths.append(out_path)
                continue
            except Exception:
                use_gtts = False
        # fallback to pyttsx3 (wav)
        out_path = out_dir / f"chunk_{index:04d}.wav"
        _synthesize_with_pyttsx3(chunk, out_path)
        chunk_paths.append(out_path)

    return chunk_paths