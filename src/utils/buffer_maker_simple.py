from pathlib import Path
import subprocess
import json
import pandas as pd
import torch
import math
from tqdm import tqdm

class BufferMaker:
    def __init__(self, audio_path, metadata_path, buffer_dir, chunk_duration=30):
        self.audio_path = Path(audio_path)
        self.metadata_path = Path(metadata_path)
        self.buffer_dir = Path(buffer_dir)
        self.chunk_duration = chunk_duration
        self.buffer_dir.mkdir(parents=True, exist_ok=True)

    def get_total_duration(self):
        cmd = [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(self.audio_path)
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        return float(result.stdout.strip())

    def buffer_maker(self):
        total_duration = self.get_total_duration()
        num_chunks = math.ceil(total_duration / self.chunk_duration)
        records = []

        print(f"Total duration: {total_duration:.2f}s. Creating {num_chunks} slices...")

        for i in tqdm(range(num_chunks), desc="items"):
            start = i * self.chunk_duration
            duration = min(self.chunk_duration, total_duration - start)
            
            output_path = self.buffer_dir / f"slice_{i:03d}.mp3"

            cmd = [
                "ffmpeg", "-y",
                "-ss", str(start),
                "-t", str(duration),
                "-i", str(self.audio_path),
                "-c:a", "libmp3lame",
                "-q:a", "2",
                str(output_path)
            ]
            
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
            
            records.append({
                "file_path": output_path,
                "file_name": output_path.name,
                "transcription": "placeholder"
            })

        pd.DataFrame(records).to_csv(self.metadata_path, index=False)
        print(f"Done! Created {len(records)} slices.")