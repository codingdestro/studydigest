import asyncio
import os
from pathlib import Path

from elevenlabs.client import ElevenLabs

from backend.errors import TranscriptionError


def _get_client() -> ElevenLabs:
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise TranscriptionError("ELEVENLABS_API_KEY is not set")
    return ElevenLabs(api_key=api_key)


def _transcribe_sync(user_path: Path, audio_file: Path) -> None:
    client = _get_client()

    with open(audio_file, "rb") as f:
        transcription = client.speech_to_text.convert(
            file=f, model_id="scribe_v2"
        )

    text = getattr(transcription, "text", None)
    if not text:
        raise TranscriptionError(f"Empty transcription result for {audio_file.name}")

    out = user_path / "transcription" / f"{audio_file.stem}.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


async def transcribe(user_path: Path) -> None:
    audio_dir = user_path / "audio"
    if not audio_dir.is_dir():
        raise TranscriptionError(f"Audio directory not found: {audio_dir}")

    transcript_dir = user_path / "transcription"
    transcript_dir.mkdir(parents=True, exist_ok=True)

    files = list(audio_dir.iterdir())
    if not files:
        raise TranscriptionError(f"No audio files found in {audio_dir}")

    tasks = [
        asyncio.to_thread(_transcribe_sync, user_path, af)
        for af in files
    ]

    results = await asyncio.gather(*tasks, return_exceptions=True)
    for r in results:
        if isinstance(r, Exception):
            raise TranscriptionError(str(r))
