import os
import subprocess


def broadcast_normalization(audio_file):
    temp_file = f"{audio_file}.temp.wav"

    cmd = [
        "ffmpeg",
        "-y", 
        "-i", audio_file, 
        "-ar", "16000", 
        "-ac", "1", 
        temp_file
    ]

    try:
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)

        os.replace(temp_file, audio_file)
        print(f"Normalization complete for {audio_file}")
        
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg failed: {e}")
        if os.path.exists(temp_file):
            os.remove(temp_file)