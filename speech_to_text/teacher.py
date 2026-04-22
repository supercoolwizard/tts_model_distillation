import httpx
import os
from fastapi import FastAPI, UploadFile, File, HTTPException
import uvicorn
from dotenv import load_dotenv

load_dotenv('local_settings.env')

app = FastAPI()

TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")
TOGETHER_URL = "https://api.together.xyz/v1/audio/transcriptions"

@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    file_content = await file.read()
    
    files = {
        "file": (file.filename, file_content, file.content_type)
    }
    
    data = {
        "model": "openai/whisper-large-v3",
        "language": "en",
        "response_format": "verbose_json",
        "timestamp_granularities[]": "segment"
    }
    
    headers = {
        "Authorization": f"Bearer {TOGETHER_API_KEY}",
        "User-Agent": "fastapi-app/1.0.0"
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
            raise HTTPException(status_code=e.response.status_code, detail=e.response.text)
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)