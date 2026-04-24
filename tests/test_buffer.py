import pytest
import json
from unittest.mock import patch, MagicMock
from pathlib import Path
from utils.buffer_maker import *

# buff = BufferMaker(
#     transcript_path=temp_json,
#     audio_path=Path("fake.mp3"),
#     metadata_path=Path("metadata.csv"),
#     buffer_dir=Path("./test_buffer")
# )

# print(buff.chunks_of_audio)