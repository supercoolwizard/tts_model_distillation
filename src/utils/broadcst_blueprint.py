from dataclasses import dataclass, field
from pathlib import Path

@dataclass
class BroadcastBlueprint:
    run_id: str
    base_data_dir: Path = Path("./data") 

    run_dir: Path = field(init=False)
    audio_file: Path = field(init=False)
    teacher_transcript: Path = field(init=False)
    audio_buffer: Path = field(init=False)

    def __post_init__(self):
        self.run_dir = self.base_data_dir / self.run_id
        self.audio_buffer = self.run_dir / "audio_buffer"
        self.audio_file = self.run_dir / f"{self.run_id}_audio.mp3"
        self.teacher_transcript = self.run_dir / "teacher_transcript.json"
        self.student_transcript = self.run_dir / "student_transcript.json"
        self.metadata = self.audio_buffer / "metadata.csv"

    def setup_filesystem(self):
        self.audio_buffer.mkdir(parents=True, exist_ok=True)