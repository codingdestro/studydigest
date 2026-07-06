from pathlib import Path

from yt_dlp import YoutubeDL

from backend.errors import DownloadError


def video_downloader(url: str, out_path: Path) -> str:
    if not out_path.exists():
        raise DownloadError(f"Output path does not exist: {out_path}")

    options = {
        "format": "bestaudio/best",
        "outtmpl": str(out_path / "vid.%(ext)s"),
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    try:
        with YoutubeDL(options) as ydl:
            ydl.download([url])
    except Exception as e:
        raise DownloadError(f"Failed to download video: {e}")

    return str(out_path / "vid.mp3")
