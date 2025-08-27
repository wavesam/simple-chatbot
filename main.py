import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()


def get_response_streaming(message: str) -> None:
    print("Bot: ", end="", flush=True)

    buffer = ""

    r = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
            "Content-Type": "application/json",
        },
        json={
            "model": "deepseek/deepseek-chat-v3.1",
            "messages": [
                {
                    "role": "system",
                    "content": "Do not use emojis or special characters in your responses.",
                },
                {"role": "user", "content": message},
            ],
            "stream": True,
        },
        stream=True,
    )

    for chunk in r.iter_content(chunk_size=1024, decode_unicode=True):
        buffer += chunk
        while True:
            try:
                # Find the next complete SSE line
                line_end = buffer.find("\n")
                if line_end == -1:
                    break
                line = buffer[:line_end].strip()
                buffer = buffer[line_end + 1 :]
                if line.startswith("data: "):
                    data = line[6:]
                    if data == "[DONE]":
                        break
                    try:
                        data_obj = json.loads(data)
                        content = data_obj["choices"][0]["delta"].get("content")
                        if content:
                            print(content, end="", flush=True)
                    except json.JSONDecodeError:
                        pass
            except Exception:
                break


while True:
    prompt = input("\nYou: ")
    if prompt.lower() == "exit":
        break
    get_response_streaming(prompt)
