from pathlib import Path

STREAMER_NAME = "erisesra"
QUOTA = 1 * 60 * 60  # hr * min * sec
BROADCASTS_BLUEPRINT = "https://www.twitch.tv/videos/"
LANGUAGE = "en"
PORT = "http://127.0.0.1:8000/transcribe"
DATA_PATH = Path("/Users/williamleonheart/Documents/tts_model_distillation/data/")
BROADCASTS_INFO_PATH = DATA_PATH / "broadcasts_info.json"