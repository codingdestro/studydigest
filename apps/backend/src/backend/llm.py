import getpass
import os
from pathlib import Path
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage, SystemMessage
from langchain.agents import create_agent

from backend.prompts import system_prompt

import json
from langchain_core.messages.ai import AIMessage
from dotenv import load_dotenv

load_dotenv()


if not os.environ.get("GROQ_API_KEY"):
    os.environ["GROQ_API_KEY"] = getpass.getpass("Enter your OpenAI API key: ")


def parse_json_string(text: str):
    text = text.strip()

    if text.startswith("```json"):
        text = text[len("```json") :].strip()
    elif text.startswith("```"):
        text = text[3:].strip()

    if text.endswith("```"):
        text = text[:-3].strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return ""


llm = ChatOpenAI(
    model="openai/gpt-oss-20b",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
)


def get_weather_tool(city: str) -> str:
    """Get weather of the current city"""
    return f"I's always sunny"


agent = create_agent(
    model=llm,
    tools=[get_weather_tool],
    system_prompt="You are a helpful assistant with tools.",
)


def create_notes():

    ai_agent = agent.invoke(
        {"messages": [{"role": "user", "content": "What is the weather in delhi."}]}
    )

    print(ai_agent["messages"][-1].content)


def generate_topics(user_path: str):

    # fetch the text files one by one from transcription path

    _transcription_path = Path(user_path, "transcription")
    content = ""
    context = ""
    if _transcription_path.exists():

        f = open(Path(user_path, "notes.txt"), "+w")
        for _file in _transcription_path.iterdir():
            print("> Creating Topic on", _file.as_posix())

            if _file.is_file():
                with open(_file, "r") as _f:
                    _content = _f.read()
                    resp: AIMessage = llm.invoke(
                        [
                            system_prompt.system_msg,
                            HumanMessage(
                                f"Content: {_content}, prev_context: {context}"
                            ),
                        ]
                    )
                    _response = parse_json_string(resp.content)

                    if _response == "":
                        return
                    content = _response["content"]
                    context = _response["summary"]
                    f.write(content)
        f.close()

    else:
        print("path does not exists", _transcription_path)


# generate_topics("../output/Y29kaW5nZGVzdHJv/Y29kaW5nZGVzdHJvMjYzNA==")
