from src.settings.config import *
from src.utils.broadcast_blueprint import *
from src.utils.buffer_maker_simple import *
from stt.student.student_piecewise import *
import csv
import pandas as pd
from tqdm import tqdm
tqdm.pandas()

with open(BROADCASTS_INFO_PATH, "r") as f:
    data = json.load(f)
    broadcast_id = data[1]["id"]

blueprint = BroadcastBlueprint(broadcast_id)
blueprint.setup_filesystem()

sm = StudentModel("UsefulSensors/moonshine-tiny")

df = pd.read_csv(blueprint.metadata)

for path in tqdm(df['file_path']):
    df["student_transcript"] = sm.forward(path)['text']

df.to_csv(blueprint.metadata, index=False)
