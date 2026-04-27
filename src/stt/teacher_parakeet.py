import httpx
import asyncio
import os

async def transcribe(together_api, file_path):
    url = "https://api.together.xyz/v1/audio/transcriptions"
    headers = {"Authorization": f"Bearer {together_api}"}
    
    with open(file_path, "rb") as f:
        files = {"file": (file_path.name, f, "audio/mpeg")}
        data = {
            "model": "nvidia/parakeet-tdt-0.6b-v3",
            "language": "en"
            # "response_format": "verbose_json",
            # "timestamp_granularities[]": "segment"
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(url, headers=headers, data=data, files=files)
            print(response.json())

# async def transcribe(client, together_api, file_path):
#     headers = {"Authorization": f"Bearer {together_api}"}
#     with open(file_path, "rb") as f:
#         files = {"file": (file_path.name, f, "audio/mpeg")}
#         response = await client.post(url, headers=headers, data=data, files=files)
#         return response.json()

# async def main():
#     async with httpx.AsyncClient() as client:
#         for file in blueprint.audio_buffer.iterdir():
#             result = await transcribe(client, api_key, file)
#             print(result)