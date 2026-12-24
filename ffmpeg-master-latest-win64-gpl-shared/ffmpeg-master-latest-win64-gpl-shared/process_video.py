import re
import subprocess
from pathlib import Path

video_dir = Path(__file__).resolve().parents[2] / "VIDEOS"
audio_dir = video_dir.parent / "AUDIOS"
ffmpeg = Path(__file__).resolve().parent / "bin" / "ffmpeg.exe"

lecture_videos = {}

for file in sorted(video_dir.iterdir()):
    match = re.search(r"lecture-(\d+)", file.name, re.IGNORECASE)
    if match:
        lecture_number = int(match.group(1))
        lecture_videos.setdefault(lecture_number, []).append(file)

audio_dir.mkdir(parents=True, exist_ok=True)

for lecture_number, video_files in sorted(lecture_videos.items()):
    for index, video_file in enumerate(video_files, start=1):
        suffix = f"-{index}" if index > 1 else ""
        output_file = audio_dir / f"lecture-{lecture_number}{suffix}.mp3"
        subprocess.run(
            [
                str(ffmpeg),
                "-hide_banner",
                "-loglevel",
                "error",
                "-y",
                "-i",
                str(video_file),
                "-vn",
                "-codec:a",
                "libmp3lame",
                "-q:a",
                "2",
                str(output_file),
            ],
            check=True,
        )
        print(output_file)