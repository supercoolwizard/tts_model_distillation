from src.settings.config import *
from src.utils.broadcast_blueprint import *
from src.utils.buffer_maker_vad import *
from stt.student.student_piecewise import *
import csv
import pandas as pd
from tqdm import tqdm
from silero_vad import load_silero_vad, read_audio, get_speech_timestamps
import json

with open(BROADCASTS_INFO_PATH, "r") as f:
    data = json.load(f)
    broadcast_id = data[1]["id"]

blueprint = BroadcastBlueprint(broadcast_id)
blueprint.setup_filesystem()

buffer = BufferMaker(
    audio_path=blueprint.audio_file,
    metadata_path=blueprint.metadata,
    buffer_dir=blueprint.audio_buffer
)

buffer.buffer_maker()