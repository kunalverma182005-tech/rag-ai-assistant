import whisper
import os
import json

model = whisper.load_model("base.en")

audios = sorted(os.listdir("AUDIOS"))

os.makedirs("JSON", exist_ok=True)

# Abhi sirf lecture 3 aur 5 process karenge
audios = ["lecture-3.mp3", "lecture-5.mp3"]

for audio in audios:

    output_file = f"JSON/{audio[:-4]}.json"

    if os.path.exists(output_file):
        print(f"Already processed: {audio}")
        continue

    number = audio[:-4].split("-", 1)[1]
    title = f"Lecture {number}"

    print(f"Processing: {title}")

    result = model.transcribe(
        audio=f"AUDIOS/{audio}",
        language="en",
        task="transcribe",
        word_timestamps=False,
        fp16=False,
        temperature=0,
        verbose=True
    )

    chunks = []

    for segment in result["segments"]:

        chunks.append({
            "number": number,
            "title": title,
            "start": segment["start"],
            "end": segment["end"],
            "text": segment["text"]
        })

    chunks_with_metadata = {
        "chunks": chunks,
        "text": result["text"]
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(chunks_with_metadata, f, indent=4)

    print(f"Completed: {audio}")

print("All selected lectures processed!")