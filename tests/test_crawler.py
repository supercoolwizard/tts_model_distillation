from src.crawler.broadcasts_crawler import *
from src.utils.broadcast_blueprint import *
from src.settings.config import *

crawler = BroadcastsCrawler(STREAMER_NAME)
crawler.get_twitch_broadcasts(BROADCASTS_INFO_PATH)

with open(BROADCASTS_INFO_PATH, "r") as f:
    data = json.load(f)
    broadcast_id = data[1]["id"]

blueprint = BroadcastBlueprint(broadcast_id)
blueprint.setup_filesystem()

crawler.download_twitch_audio(
    BROADCASTS_BLUEPRINT + blueprint.run_id, 
    blueprint.run_dir, 
    blueprint.run_id)
