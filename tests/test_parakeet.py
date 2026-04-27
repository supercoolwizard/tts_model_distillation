import os
from dotenv import load_dotenv
from pathlib import Path

from src.stt.teacher_parakeet import *
from src.settings.config import *
from src.utils.broadcast_blueprint import *
from src.utils.buffer_maker import *

load_dotenv('src/settings/local_settings.env')

with open(BROADCASTS_INFO_PATH, "r") as f:
    data = json.load(f)
    broadcast_id = data[1]["id"]

blueprint = BroadcastBlueprint(broadcast_id)
blueprint.setup_filesystem()

for file in blueprint.audio_buffer.iterdir():
    asyncio.run(transcribe(os.getenv('TOGETHER_API_KEY'), file))
    break
