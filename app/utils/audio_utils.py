from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Iterable, List, Tuple

from shutil import which


def _can_use_ffmpeg() -> bool:
    return which("ffmpeg") is not None


def _transcode_to_wav(inputs: List[Path], tmp_dir: Path) -> List[Path]:
    wavs: List[Path] = []
    for idx, src in enumerate(inputs, start=1):
        out = tmp_dir / f"norm_{idx:04d}.wav"
        cmd = [
            "ffmpeg", "-y",
            "-i", str(src),
            "-ar", "44100",
            "-ac", "2",
            str(out),
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        wavs.append(out)
    return wavs


def _concat_wavs_to_mp3(wavs: List[Path], outputs_dir: Path, stem: str) -> Path:
    list_file = outputs_dir / f"{stem}_list.txt"
    with list_file.open("w", encoding="utf-8") as f:
        for w in wavs:
            f.write(f"file '{w.as_posix()}'\n")
    out_wav = outputs_dir / f"{stem}.wav"
    out_mp3 = outputs_dir / f"{stem}.mp3"
    # concat demuxer (requires exact same format; ensured via transcode)
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file), "-c", "copy", str(out_wav)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    # encode to mp3
    subprocess.run([
        "ffmpeg", "-y", "-i", str(out_wav), "-codec:a", "libmp3lame", "-b:a", "128k", str(out_mp3)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    try:
        out_wav.unlink(missing_ok=True)
        list_file.unlink(missing_ok=True)
    except Exception:
        pass
    return out_mp3


def assemble_audio_output(chunk_files: Iterable[Path], outputs_dir: str, stem: str) -> Tuple[Path, str]:
    outputs = Path(outputs_dir)
    outputs.mkdir(parents=True, exist_ok=True)

    chunk_paths: List[Path] = [Path(p) for p in chunk_files]

    if _can_use_ffmpeg():
        with tempfile.TemporaryDirectory(prefix="abook_") as tmp:
            tmp_dir = Path(tmp)
            wavs = _transcode_to_wav(chunk_paths, tmp_dir)
            out_mp3 = _concat_wavs_to_mp3(wavs, outputs, stem)
            return out_mp3, "mp3"

    zip_path = outputs / f"{stem}.zip"
    shutil.make_archive(base_name=str(zip_path.with_suffix("")), format="zip", root_dir=str(chunk_paths[0].parent))
    return zip_path, "zip"