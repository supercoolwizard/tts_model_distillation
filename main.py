from src.crawler.broadcasts_crawler import BroadcastsCrawler
from pathlib import Path
from src.settings.paths import *
from src.settings.config import *
import subprocess
import json
import requests
from speech_to_text.student import *
from src.utils.buffer_maker import *
import os
from multiprocessing import Process
import uvicorn
from speech_to_text.teacher import app


def run_my_server():
    uvicorn.run(app, host="0.0.0.0", port=8000)


def run_transcription_teacher(audio_file, port, teacher_transcript_path):
    with open(audio_file, "rb") as f:
        files = {"file": f}
        
        print(f"Sending {audio_file} to FastAPI...")
        response = requests.post(port, files=files)
        
        if response.status_code == 200:
            print("Transcription Received:")
            data = response.json()

            with open(teacher_transcript_path, "w", encoding="utf-8") as trans:
                json.dump(data, trans, indent=4, ensure_ascii=False)
        else:
            print(f"Error: {response.status_code}")
            print(response.text)


if __name__ == "__main__":
    server_proc = Process(target=run_my_server)
    server_proc.start()
    
    crawler = BroadcastsCrawler(STREAMER_NAME)
    broadcasts_list = crawler.get_twitch_broadcasts()

    if not broadcasts_list:
        print("Nothing to download")
    else:
        quota_count = 0

        for entry in broadcasts_list:
            if quota_count > QUOTA:
                break
            
            broadcast_id = entry["id"]

            p = get_run_paths(broadcast_id)

            with open(p.broadcasts_info, "w") as f:
                json.dump(broadcasts_list, f, indent=4)

            url = BROADCASTS_BLUEPRINT + broadcast_id

            if os.path.isdir(p.root) is False and len(os.listdir(p.root)) == 0:
                crawler.download_twitch_audio(url, p.root, broadcast_id)
                broadcast_normalization(p.audio_file)
            
                quota_count += entry["lengthSeconds"]
                print(f"Total time downloaded: {quota_count} seconds")

            #
            run_transcription_teacher(p.audio_file, PORT, p.teacher_transcript)
            run_transcription_student(LANGUAGE, p.audio_file, p.student_transcript)

            #
            global_chunks = audio_slices_finder(p.teacher_transcript)

            buffer_and_metadata_maker(chunks_of_audio=global_chunks, 
                                      audio_path=p.audio_file, 
                                      metadata_path=p.metadata, 
                                      buffer_dir=p.audio_buffer)
        
    server_proc.terminate()

