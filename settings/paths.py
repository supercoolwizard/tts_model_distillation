from pathlib import Path
from types import SimpleNamespace

DATA_PATH = Path("/Users/williamleonheart/Documents/tts_twitch_data/data/")

def get_run_paths(run_id: str):
    run_dir = DATA_PATH / run_id
    return SimpleNamespace(
        root = run_dir,
        audio_buffer = run_dir / "audio_buffer",
        metadata = run_dir / "audio_buffer" / "metadata.csv",
        audio_file = run_dir / f"{run_id}_audio.mp3",
        teacher_transcript = run_dir / "teacher_transcript.json",
        student_transcript = run_dir / "student_transcript.json",
        broadcasts_info = DATA_PATH / "streamer_data.json"
    )

# dummy_id = "2745552628"
# p = get_run_paths(dummy_id)

