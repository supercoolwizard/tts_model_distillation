import librosa
import torch
from moonshine_voice import Transcriber, ModelArch, get_model_for_language
import subprocess
from paths import *
from config import *
import json

TRANSCRIPT_PATH = TEMP_TRANSCRIPTS_PATH / "dummy_slice_1_transcript_moonshine_raw.json"
AUDIO_PATH = "/Users/williamleonheart/Documents/tts_model_distillation/buffer/dummy_slice_1.mp3"

def run_transcription():
    model_path, model_arch = get_model_for_language(LANGUAGE, wanted_model_arch=ModelArch.TINY)
    transcriber = Transcriber(
        model_path=model_path, 
        model_arch=model_arch
    )

    audio, sr = librosa.load(AUDIO_PATH, sr=16000)

    transcript = transcriber.transcribe_without_streaming(
        audio_data=audio,
        sample_rate=sr
    )

    with open(TRANSCRIPT_PATH, "w", encoding="utf-8") as f:
        local_data = []

        for id, line in enumerate(transcript.lines):
            data = {
                "id": id,
                "text": line.text,
                "start": float(f"{line.start_time:.3f}"),
                "end": float(f"{line.start_time+line.duration:.3f}"),
            }
            local_data.append(data)
        
        global_data = {
            "language": LANGUAGE,
            "duration": librosa.get_duration(y=audio, sr=sr),
            "text": " ".join(line["text"] for line in local_data),
            "segments": local_data,
        }

        json.dump(global_data, f, indent=4, ensure_ascii=False)
            
    transcriber.close()


if __name__ == "__main__":
    run_transcription()
