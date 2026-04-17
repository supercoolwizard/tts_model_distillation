import requests
import json
from paths import *

URL = "http://127.0.0.1:8000/transcribe"

TRANSCRIPT_PATH = TEMP_TRANSCRIPTS_PATH / "dummy_slice_1_transcript_whisper_large_raw.json"
file_path = "/Users/williamleonheart/Documents/tts_model_distillation/buffer/dummy_slice_1.mp3"

def send_file():
    with open(file_path, "rb") as f:
        files = {"file": f}
        
        print(f"Sending {file_path} to FastAPI...")
        response = requests.post(URL, files=files)
        
        if response.status_code == 200:
            print("Transcription Received:")

            data = response.json()

            with open(TRANSCRIPT_PATH, "w", encoding="utf-8") as trans:
                json.dump(data, trans, indent=4, ensure_ascii=False)
        else:
            print(f"Error: {response.status_code}")
            print(response.text)


if __name__ == "__main__":
    send_file()