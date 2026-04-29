from src.crawler.broadcasts_crawler import *
from src.utils.broadcast_blueprint import *
from src.settings.config import *
from stt.student.student_native import *

with open(BROADCASTS_INFO_PATH, "r") as f:
    data = json.load(f)
    broadcast_id = data[1]["id"]

blueprint = BroadcastBlueprint(broadcast_id)
blueprint.setup_filesystem()

sm = MoonshineTranscriber(LANGUAGE)
sm.transcribe(blueprint.audio_file, blueprint.student_transcript)

