import subprocess
from pathlib import Path

from backend.errors import AudioSplitError


def split_audio(user_path: Path, chunk_duration: int = 60) -> None:
    audio_dir = user_path / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)

    source = user_path / "vid.mp3"
    if not source.exists():
        raise AudioSplitError(f"Source audio not found: {source}")

    out_pattern = str(audio_dir / "%03d.mp3")
    command = [
        "ffmpeg",
        "-i", str(source),
        "-f", "segment",
        "-segment_time", str(chunk_duration),
        "-c", "copy",
        "-reset_timestamps", "1",
        out_pattern,
        "-y",
    ]

    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        raise AudioSplitError(f"ffmpeg failed: {result.stderr.strip()}")
