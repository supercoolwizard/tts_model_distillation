from pathlib import Path
import subprocess
import json
import pandas as pd


class BufferMaker:
    def __init__(self, transcript_path, audio_path, metadata_path, buffer_dir):
        self.transcript_path = transcript_path
        self.audio_path = audio_path, 
        self.metadata_path = metadata_path, 
        self.buffer_dir = buffer_dir

        self.chunks_of_audio = self.audio_slices_finder()

    def audio_slices_finder(self):
        with open(self.transcript_path, "r", encoding="utf-8") as f:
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

        chunks_of_audio = []
        for chunk in chunked_segments:
            chunks_of_audio.append((chunk['start'], chunk['end'], chunk['text']))
        
        return chunks_of_audio


    def buffer_maker(self):
        metadata = pd.DataFrame({
            "file_name": [],
            "transcription": []
        })

        for i, (start, end, text) in enumerate(self.chunks_of_audio):
            duration = end - start
            output_path = self.buffer_dir / f"slice_{i:03d}.mp3"

            new_row = pd.DataFrame({'file_name': [str(output_path)], 'transcription': [text]})
            metadata = pd.concat([metadata, new_row], ignore_index=True)
            
            cmd = [
                "ffmpeg",
                "-y",
                "-ss", str(start),
                "-t", str(duration),
                "-i", str(self.audio_path),
                "-c", "copy",
                str(output_path)
            ]
            
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
        
        metadata.to_csv(self.metadata_path, index=False)


# if __name__ == "__main__":
    
#     buff = BufferMaker(transcript_path=, 
#                        audio_path=, 
#                        metadata_path=, 
#                        buffer_dir=)
    
#     buff.buffer_maker()

#     # buffer_and_metadata_maker(chunks_of_audio=global_chunks, 
#     #                           audio_path=p.audio_file, 
#     #                           metadata_path=p.metadata, 
#     #                           buffer_dir=p.audio_buffer)
