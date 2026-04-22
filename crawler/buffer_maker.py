from pathlib import Path
from settings.paths import *
from settings.config import *

import subprocess
import json
import pandas as pd


def audio_slices_finder(path_to_transcript):
    with open(path_to_transcript, "r", encoding="utf-8") as f:
        data = json.load(f)

    segments = data["segments"]
    chunked_segments = []

    current_chunk_start = segments[0]["start"]
    current_chunk_text = ""
    last_end_time = segments[0]["end"]

    for i, seg in enumerate(segments):
        potential_end = seg["end"]
        duration = potential_end - current_chunk_start
        
        if duration <= 30.0:
            current_chunk_text += " " + seg["text"]
            last_end_time = seg["end"]
        else:
            chunked_segments.append({
                "start": round(current_chunk_start, 3),
                "end": round(last_end_time, 3),
                "duration": round(last_end_time - current_chunk_start, 3),
                "text": current_chunk_text.strip()
            })
            
            current_chunk_start = seg["start"]
            current_chunk_text = seg["text"]
            last_end_time = seg["end"]

    chunked_segments.append({
        "start": round(current_chunk_start, 3),
        "end": round(last_end_time, 3),
        "duration": round(last_end_time - current_chunk_start, 3),
        "text": current_chunk_text.strip()
    })

    global_chunks = []
    for chunk in chunked_segments:
        global_chunks.append((chunk['start'], chunk['end'], chunk['text']))
    
    return global_chunks


def buffer_and_metadata_maker(chunks_of_audio, audio_path, metadata_path, buffer_dir):
    metadata = pd.DataFrame({
        "file_name": [],
        "transcription": []
    })

    for i, (start, end, text) in enumerate(chunks_of_audio):
        duration = end - start
        output_path = buffer_dir / f"slice_{i:03d}.mp3"

        new_row = pd.DataFrame({'file_name': [str(output_path)], 'transcription': [text]})
        metadata = pd.concat([metadata, new_row], ignore_index=True)
        
        cmd = [
            "ffmpeg",
            "-y",
            "-ss", str(start),
            "-t", str(duration),
            "-i", str(audio_path),
            "-c", "copy",
            str(output_path)
        ]
        
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    
    metadata.to_csv(metadata_path, index=False)


if __name__ == "__main__":
    global_chunks = audio_slices_finder(p.teacher_transcript)

    buffer_and_metadata_maker(chunks_of_audio=global_chunks, 
                              audio_path=p.audio_file, 
                              metadata_path=p.metadata, 
                              buffer_dir=p.audio_buffer)
