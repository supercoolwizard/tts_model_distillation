import librosa
import torch
from moonshine_voice import Transcriber, ModelArch, get_model_for_language
import subprocess
from src.settings.paths import *
from src.settings.config import *
import json

def run_transcription_student(language, audio_path, student_transcript):
    model_path, model_arch = get_model_for_language(language, wanted_model_arch=ModelArch.TINY)
    transcriber = Transcriber(
        model_path=model_path, 
        model_arch=model_arch
    )

    audio, sr = librosa.load(audio_path, sr=16000)

    transcript = transcriber.transcribe_without_streaming(
        audio_data=audio,
        sample_rate=sr
    )

    with open(student_transcript, "w", encoding="utf-8") as f:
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
            "language": language,
            "duration": librosa.get_duration(y=audio, sr=sr),
            "text": " ".join(line["text"] for line in local_data),
            "segments": local_data,
        }

        json.dump(global_data, f, indent=4, ensure_ascii=False)
            
    transcriber.close()


if __name__ == "__main__":
    pass
    # run_transcription_student()
