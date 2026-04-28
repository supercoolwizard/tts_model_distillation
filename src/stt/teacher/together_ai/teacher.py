import httpx
import asyncio
import os

async def transcribe(client, model, api_key, file):
    url = "https://api.together.xyz/v1/audio/transcriptions"
    headers = {"Authorization": f"Bearer {api_key}"}
    with open(file, "rb") as f:
        files = {"file": (file.name, f, "audio/mpeg")}
        data = {
            "model": model,
            "language": "en"
        }
        response = await client.post(url, headers=headers, data=data, files=files)
        return response.json()


    