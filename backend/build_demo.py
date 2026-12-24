import json
from pathlib import Path
from embedding_service import create_embeddings

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "demo_notes.json", encoding="utf-8") as f:
    notes = json.load(f)

texts = [note["text"] for note in notes]

embeddings = create_embeddings(texts)

for note, embedding in zip(notes, embeddings):
    note["embedding"] = embedding

with open(BASE_DIR / "demo_vectors.json", "w", encoding="utf-8") as f:
    json.dump(notes, f)

print("Demo embeddings generated:", len(embeddings))
