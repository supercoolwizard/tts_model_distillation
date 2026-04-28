import os
from dotenv import load_dotenv
from pathlib import Path
import asyncio
from tqdm import tqdm
import pandas as pd
from src.stt.teacher.local.teacher import *
from src.settings.config import *
from src.utils.broadcast_blueprint import *
from src.utils.buffer_maker import *

#

with open(BROADCASTS_INFO_PATH, "r") as f:
    data = json.load(f)
    broadcast_id = data[1]["id"]

blueprint = BroadcastBlueprint(broadcast_id)
blueprint.setup_filesystem()

#

tqdm.pandas()

tm = TeacherModel("nvidia/parakeet-ctc-1.1b")

df = pd.read_csv(blueprint.metadata)

for path in tqdm(df['file_path']):
    df["teacher_transcript"] = tm.forward(path)['text']

df.to_csv(blueprint.metadata, index=False)


