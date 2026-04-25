from pathlib import Path
import subprocess
import json
import pandas as pd
import torch
from silero_vad import load_silero_vad, read_audio, get_speech_timestamps


class BufferMaker:
    def __init__(self, audio_path, metadata_path, buffer_dir):
        self.audio_path = Path(audio_path)
        self.metadata_path = Path(metadata_path)
        self.buffer_dir = Path(buffer_dir)
        self.buffer_dir.mkdir(parents=True, exist_ok=True)

        self.model = load_silero_vad()

        self.chunks_of_audio = self.audio_slices_finder()

    def audio_slices_finder(self):
        audio = read_audio(str(self.audio_path))

        speech_timestamps = get_speech_timestamps(
            audio,
            self.model,
            return_seconds=True,
        )

        chunked_segments = []
        if not speech_timestamps:
            return []

        current_start = speech_timestamps[0]['start']
        current_end = speech_timestamps[0]['end']
        
        for i in range(1, len(speech_timestamps)):
            seg_start = speech_timestamps[i]['start']
            seg_end = speech_timestamps[i]['end']
            
            if seg_end - current_start > 30.0:
                chunked_segments.append((current_start, current_end))
                current_start = seg_start
                current_end = seg_end
            else:
                current_end = seg_end

        chunked_segments.append((current_start, current_end))
        
        return chunked_segments


    def buffer_maker(self):
        records = []

        for i, (start, end) in enumerate(self.chunks_of_audio):
            duration = end - start
            output_path = self.buffer_dir / f"slice_{i:03d}.mp3"

            cmd = [
                "ffmpeg", "-y",
                "-ss", f"{start:.3f}",
                "-t", f"{duration:.3f}",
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