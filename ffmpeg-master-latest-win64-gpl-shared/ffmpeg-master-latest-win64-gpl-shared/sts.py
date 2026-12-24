import whisper
import json

model = whisper.load_model("small.en")

result = model.transcribe(
    audio="AUDIOS/lecture-1.mp3",
    language="en",
    task="transcribe",
    word_timestamps=False,
    fp16=False
)

chunks = []

for segment in result["segments"]:
    chunks.append({
        "start": segment["start"],
        "end": segment["end"],
        "text": segment["text"]
    })

print(chunks)

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=4)

print("Chunks saved successfully!")