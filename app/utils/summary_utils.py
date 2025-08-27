from __future__ import annotations

import os
from typing import Optional

from sumy.nlp.tokenizers import Tokenizer
from sumy.parsers.plaintext import PlaintextParser
from sumy.summarizers.lex_rank import LexRankSummarizer

try:
    from openai import OpenAI
except Exception:  # noqa: BLE001
    OpenAI = None  # type: ignore


_DEF_MAX_SENTENCES = 10


def _extractive_summary(text: str, sentences_count: int) -> str:
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = LexRankSummarizer()
    sentences = summarizer(parser.document, sentences_count)
    return " ".join(str(s) for s in sentences)


def _openai_summary(text: str, sentences_count: int) -> Optional[str]:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or OpenAI is None:
        return None
    try:
        client = OpenAI(api_key=api_key)
        prompt = (
            "Summarize the following text clearly and concisely in up to "
            f"{sentences_count} sentences. Return plain text only.\n\n{text[:20000]}"
        )
        chat = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=800,
        )
        return chat.choices[0].message.content or ""
    except Exception:
        return None


def summarize_text(text: str, max_sentences: int = _DEF_MAX_SENTENCES) -> str:
    if not text:
        return ""
    ai = _openai_summary(text, sentences_count=max_sentences)
    if ai:
        return ai.strip()
    return _extractive_summary(text, sentences_count=max_sentences).strip()