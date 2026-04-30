import numpy as np
import subprocess
import os
from pathlib import Path
import json


class BroadcastsCrawler:
    def __init__(self, streamer_name):
        self.streamer_name = streamer_name

    def get_twitch_broadcasts(self, path_to_json):
        cmd = ["twitch-dl", 
                "videos", 
                self.streamer_name, 
                "--all", 
                "--json"]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        
        json_data = json.loads(result.stdout)
        all_videos = []

        video_entries = json_data.get("videos", [])

        for video in video_entries:
                data = {
                    "title": video.get("title"),
                    "id": video.get("id"),
                    "url": video.get("url"),
                    "lengthSeconds": video.get("lengthSeconds"),
                    "game": (video.get("game") or {}).get("name", "Unknown"),
                }
                all_videos.append(data)

        with open(path_to_json, "w") as f:
            json.dump(all_videos, f, indent=4)


    def download_twitch_audio(self, video_url, save_dir, id, time_range):
        save_file = save_dir / f"{id}_audio.mp3"
        start, end = time_range
    
        if save_file.exists():
            print(f"File {save_file.name} already exists. Skipping.")
            return False
        
        save_dir.mkdir(parents=True, exist_ok=True)
        
        command = [
            "yt-dlp",
            "-x",
            "--audio-format", "mp3",
            "--audio-quality", "0",
            "--concurrent-fragments", "10",
            "-o", str(save_file),
            "--newline",
            "--progress",
            "--download-sections", f"*{start}-{end}",
            "--force-keyframes-at-cuts",
            video_url,
        ]
        
        print(f"Starting audio download for: {video_url}")
        subprocess.run(command, check=True)


