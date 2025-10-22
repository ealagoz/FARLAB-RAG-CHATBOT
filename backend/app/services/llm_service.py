# backend/app/service/llm_service.py

import httpx
import json
import os
from dotenv import load_dotenv
from typing import AsyncGenerator

# Load .env variables
load_dotenv()

# These values should match .env file
OLLAMA_URL = os.getenv("OLLAMA_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")

async def get_llm_response_stream(prompt: str) -> AsyncGenerator[str, None]:
    """
    Sends a prompt to the Ollama API and streams the response.
    """
    async with httpx.AsyncClient(timeout=60.0) as client:
        request_body = {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": True
        }
        async with client.stream("POST", f"{OLLAMA_URL}/api/generate", json=request_body) as response:
            # Raise an exception if the API call fails
            response.raise_for_status()
            buffer = ""
            async for chunk in response.aiter_bytes():
                buffer += chunk.decode("utf-8")
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    if line:
                        try:
                            # Each line from Ollama is a JSON object
                            json_data = json.loads(line)
                            # If the response is not done and has actual content, yield the text part
                            if not json_data.get("done", False):
                                    # response_piece = {
                                    #     "answer": json_data.get("response", ""),
                                    #     "sources": []
                                    # }
                                    # yield f"data: {json.dumps(response_piece)}\n\n"
                                    yield json_data.get("response", "")
                        except json.JSONDecodeError:
                            print(f"Warning: Could not decode JSON line from Ollama: {line}")