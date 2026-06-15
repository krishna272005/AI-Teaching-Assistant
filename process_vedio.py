import os
import subprocess

files = os.listdir("videos")

for file in files:
    if file.endswith(".mp4"):
        file_name = os.path.splitext(file)[0]

        print("Converting:", file_name)

        subprocess.run([
            "ffmpeg",
            "-i", f"videos/{file}",
            f"audios/{file_name}.mp3"
        ])