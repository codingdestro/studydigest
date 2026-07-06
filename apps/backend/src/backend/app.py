import asyncio
from pathlib import Path
from backend.llm import generate_topics
from dotenv import load_dotenv

from backend.utils import audio_splitter, downloader, transcriber, uid


load_dotenv()


async def main():
    username = "codingdesto"
    video_url = "https://www.youtube.com/watch?v=e9lnsKot_SQ"

    uuid, wid = uid.generate_id(username)
    print(f"UID -> {uuid} | WID -> {wid}")

    user_path = Path("output", uuid, wid)
    user_path.mkdir(parents=True, exist_ok=True)

    downloader.video_downloader(video_url, user_path)
    audio_splitter.split_audio(user_path, 300)

    print("Audio extracted successfully!")
    await transcriber.transcribe(user_path)
    generate_topics(user_path)


if __name__ == "__main__":
    asyncio.run(main())
