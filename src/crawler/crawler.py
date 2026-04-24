from src.crawler.broadcasts_crawler import BroadcastsCrawler
from pathlib import Path
from src.settings.paths import *
from src.settings.config import *
import subprocess

def broadcast_normalization(audio_file):
    cmd = [
        "ffmpeg",
        "-i", {audio_file},
        "-ar", 16000,
        audio_file
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)


if __name__ == "__main__":
    pass

    # crawler = BroadcastsCrawler(STREAMER_NAME, p.broadcasts_info)
    # broadcasts_list = crawler.get_twitch_broadcasts()

    # if not broadcasts_list:
    #     print("Nothing to download")
    # else:
    #     quota_count = 0

    #     for entry in broadcasts_list:
    #         if quota_count > QUOTA:
    #             break
            
    #         broadcast_id = entry["id"]
    #         url = BROADCASTS_BLUEPRINT + entry["id"]

    #         current_audio_dir = DATA_PATH / broadcast_id
    #         current_audio_dir.mkdir(parents=True, exist_ok=True)

    #         crawler.download_twitch_audio(url, current_audio_dir, broadcast_id)
            
    #         quota_count += entry["lengthSeconds"]
    #         print(f"Total time downloaded: {quota_count} seconds")