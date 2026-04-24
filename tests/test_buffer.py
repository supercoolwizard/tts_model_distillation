from src.settings.config import *
from src.utils.broadcast_blueprint import *
from src.utils.buffer_maker import *

with open(BROADCASTS_INFO_PATH, "r") as f:
    data = json.load(f)
    broadcast_id = data[1]["id"]

blueprint = BroadcastBlueprint(broadcast_id)
blueprint.setup_filesystem()

buffer = BufferMaker(
    transcript_path=blueprint.student_transcript,
    audio_path=blueprint.audio_file,
    metadata_path=blueprint.metadata,
    buffer_dir=blueprint.audio_buffer
)

print(buffer.chunks_of_audio)