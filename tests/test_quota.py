from src.settings.config import *
from src.utils.broadcast_blueprint import *
from src.utils.quota_filler import *

quota_settings = quota_filler(QUOTA, BROADCASTS_INFO_PATH)
print(QUOTA)
print(quota_settings)

for i in quota_settings:
    print(quota_settings[i])