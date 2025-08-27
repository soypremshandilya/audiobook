from __future__ import annotations

from pathlib import Path

from pdfminer.high_level import extract_text as pdfminer_extract_text
from PyPDF2 import PdfReader


def _clean_text(text: str) -> str:
    normalized = "\n".join(line.strip() for line in text.splitlines())
    return "\n".join(chunk for chunk in normalized.split("\n") if chunk)


def extract_text_from_pdf(pdf_path: str) -> str:
    path = Path(pdf_path)
    if not path.exists():
        return ""

    try:
        text = pdfminer_extract_text(str(path))
        text = _clean_text(text)
        if text and len(text) > 20:
            return text
    except Exception:  # noqa: BLE001
        pass

    try:
        reader = PdfReader(str(path))
        pages_text = []
        for page in reader.pages:
            try:
                pages_text.append(page.extract_text() or "")
            except Exception:  # noqa: BLE001
                pages_text.append("")
        text = _clean_text("\n".join(pages_text))
        return text
    except Exception:  # noqa: BLE001
        return ""