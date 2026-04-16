import os
from fastapi import FastAPI, UploadFile, File, HTTPException
import httpx
from dotenv import load_dotenv, find_dotenv
import json

from together import Together
import uvicorn


load_dotenv('../local_settings.env')

app = FastAPI()

TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")
TOGETHER_URL = "https://api.together.xyz/v1/audio/transcriptions"

@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    if not TOGETHER_API_KEY:
        raise HTTPException(status_code=500, detail="Together API Key not configured")

    content = await file.read()

    files = {
        "file": (file.filename, content, file.content_type)
    }
    data = {
        "model": "openai/whisper-large-v3",
        "language": "en",
        "response_format": "json"
    }
    headers = {
        "Authorization": f"Bearer {TOGETHER_API_KEY}"
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                TOGETHER_URL,
                headers=headers,
                data=data,
                files=files,
                timeout=60.0
            )
            response.raise_for_status()
            return response.json()
            
        except httpx.HTTPStatusError as e:
            return {"error": "Together AI error", "details": e.response.text}
        except Exception as e:
            return {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)