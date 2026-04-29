from src.crawler.broadcasts_crawler import *
from src.utils.broadcast_blueprint import *
from src.settings.config import *

from src.settings.config import *
from src.utils.broadcast_blueprint import *
from src.utils.quota_filler import *

crawler = BroadcastsCrawler(STREAMER_NAME)
crawler.get_twitch_broadcasts(BROADCASTS_INFO_PATH)

quota_settings = quota_filler(QUOTA, BROADCASTS_INFO_PATH)
print(QUOTA)
print(quota_settings)

for broadcast_id in quota_settings:
    blueprint = BroadcastBlueprint(broadcast_id)
    blueprint.setup_filesystem()

    crawler.download_twitch_audio(
        BROADCASTS_BLUEPRINT + blueprint.run_id, 
        blueprint.run_dir, 
        blueprint.run_id,
        quota_settings[broadcast_id])

