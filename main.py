from src.settings.config import *
from src.utils.broadcast_blueprint import *
from src.utils.buffer_maker_simple import *
from stt.student.student_piecewise import *
from stt.teacher.together_ai.teacher import *
from src.crawler.broadcasts_crawler import *
import pandas as pd
from tqdm import tqdm
import os
from dotenv import load_dotenv
from pathlib import Path
import asyncio
from tqdm import tqdm
import pandas as pd
import httpx

crawler = BroadcastsCrawler(STREAMER_NAME)
crawler.get_twitch_broadcasts(BROADCASTS_INFO_PATH)

#

with open(BROADCASTS_INFO_PATH, "r") as f:
    data = json.load(f)
    broadcast_id = data[1]["id"]

blueprint = BroadcastBlueprint(broadcast_id)
blueprint.setup_filesystem()

#

tqdm.pandas()

load_dotenv('src/settings/local_settings.env')
api_key = os.getenv('TOGETHER_API_KEY')
model = "nvidia/parakeet-tdt-0.6b-v3"

df = pd.read_csv(blueprint.metadata)

async def main():
    async with httpx.AsyncClient() as client:
        for path in tqdm(df['file_path']):
            result = await transcribe(client, model, api_key, Path(path))
            df["teacher_transcript"] = result['text']

asyncio.run(main())

df.to_csv(blueprint.metadata, index=False)

#

sm = StudentModel("UsefulSensors/moonshine-tiny")

df = pd.read_csv(blueprint.metadata)

for path in tqdm(df['file_path']):
    df["student_transcript"] = sm.forward(path)['text']

df.to_csv(blueprint.metadata, index=False)



