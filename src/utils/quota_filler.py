import json

def quota_filler(desired_quota, broadcasts_info_json):
    with open(broadcasts_info_json, "r") as f:
        data = json.load(f)

    broadcasts_to_fetch = {}
    duration_left = desired_quota

    for i in data:
        if duration_left <= 0:
            break

        current_id = i['id']
        current_duration = i['lengthSeconds']

        start_time = 0

        if current_duration > duration_left:
            end_time = duration_left
            duration_left = 0
        else:
            end_time = current_duration
            duration_left -= current_duration

        broadcasts_to_fetch[current_id] = [start_time, end_time]
        
    return broadcasts_to_fetch

        