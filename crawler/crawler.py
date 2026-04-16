from crawler.broadcasts_crawler import BroadcastsCrawler
from pathlib import Path
from paths import *
from config import *

if __name__ == "__main__":
    crawler = BroadcastsCrawler(STREAMER_NAME, BROADCASTS_INFO)
    broadcasts_list = crawler.get_twitch_broadcasts()

    if not broadcasts_list:
        print("Nothing to download")
    else:
        quota_count = 0

        for entry in broadcasts_list:
            if quota_count > QUOTA:
                break
            
            broadcast_id = entry["id"]
            url = BROADCASTS_BLUEPRINT + entry["id"]

            current_audio_dir = DATA_PATH / broadcast_id
            current_audio_dir.mkdir(parents=True, exist_ok=True)

            crawler.download_twitch_audio(url, current_audio_dir, broadcast_id)
            
            quota_count += entry["lengthSeconds"]
            print(f"Total time downloaded: {quota_count} seconds")