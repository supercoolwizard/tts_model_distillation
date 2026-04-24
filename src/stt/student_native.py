import librosa
import torch
from moonshine_voice import Transcriber, ModelArch, get_model_for_language
import subprocess
from src.settings.paths import *
from src.settings.config import *
import json


class MoonshineTranscriber:
    def __init__(self, language, model_size: ModelArch = ModelArch.TINY):
        self.language = language
        model_path, model_arch = get_model_for_language(language, wanted_model_arch=model_size)
        
        self.transcriber = Transcriber(
            model_path=model_path, 
            model_arch=model_arch
        )

    def transcribe(self, audio_path, output_json_path):
        audio, sr = librosa.load(audio_path, sr=16000)

        transcript = self.transcriber.transcribe_without_streaming(
            audio_data=audio,
            sample_rate=sr
        )

        segments = []
        for i, line in enumerate(transcript.lines):
            segments.append({
                "id": i,
                "text": line.text.strip(),
                "start": round(float(line.start_time), 3),
                "end": round(float(line.start_time + line.duration), 3),
            })
        
        output_data = {
            "language": self.language,
            "duration": float(librosa.get_duration(y=audio, sr=sr)),
            "text": " ".join(seg["text"] for seg in segments),
            "segments": segments,
        }

        with open(output_json_path, "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=4, ensure_ascii=False)

        return output_data
