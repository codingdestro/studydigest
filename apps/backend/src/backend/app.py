import asyncio
from pathlib import Path

from backend.utils import audio_splitter, downloader, transcriber, uid


async def main():
    username = "codingdesto"
    video_url = "https://www.youtube.com/watch?v=9JPnN1Z_iSY"

    uuid, wid = uid.generate_id(username)
    print(f"UID -> {uuid} | WID -> {wid}")

    user_path = Path("output", uuid, wid)
    user_path.mkdir(parents=True, exist_ok=True)

    downloader.video_downloader(video_url, user_path)
    audio_splitter.split_audio(user_path, 120)

    print("Audio extracted successfully!")
    await transcriber.transcribe(user_path)

    # file_merge(user_path)
    # llm.create_notes(user_path)


if __name__ == "__main__":
    asyncio.run(main())
