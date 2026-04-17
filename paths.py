from pathlib import Path

DATA_PATH = Path("/Users/williamleonheart/Documents/tts_twitch_data/data/")
BROADCASTS_INFO = DATA_PATH / "streamer_data.json"

DUMMY_ID = "2745552628"
DUMMY_VIDEO_INPUT = DATA_PATH / DUMMY_ID / f"{DUMMY_ID}_final.mp4"
DUMMY_AUDIO_INPUT = DATA_PATH / DUMMY_ID / f"{DUMMY_ID}_audio.mp3"

WORKING_DIR = Path("/Users/williamleonheart/Documents/tts_model_distillation/")
BUFFER_PATH = WORKING_DIR / "buffer"
TEMP_TRANSCRIPTS_PATH = WORKING_DIR / "temp_transcripts"

