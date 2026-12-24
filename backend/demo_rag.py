import os
import json
import math
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
from embedding_service import create_embeddings

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with open(BASE_DIR / "demo_vectors.json", encoding="utf-8") as f:
    notes = json.load(f)

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0

def generate_answer(question):

    query_vector = create_embeddings(
        [question],
        task_type="RETRIEVAL_QUERY"
    )[0]

    ranked = sorted(
        notes,
        key=lambda note: cosine_similarity(
            query_vector, note["embedding"]
        ),
        reverse=True
    )

    selected = ranked[:3]

    context = "\n".join(
        note["text"] for note in selected
    )

    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "You are a Python teaching assistant. Answer using the provided notes. If context is insufficient, say so. Explain simply using Markdown."
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion: {question}"
            }
        ]
    )

    return {
        "answer": completion.choices[0].message.content,
        "sources": [
            {"topic": note["topic"], "text": note["text"]}
            for note in selected
        ]
    }

if __name__ == "__main__":
    question = input("Ask a question: ")
    print(generate_answer(question)["answer"])
