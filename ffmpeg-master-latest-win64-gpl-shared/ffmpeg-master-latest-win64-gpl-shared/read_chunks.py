
import os
import json
import pandas as pd
import ollama
import numpy as np

from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv
from groq import Groq


# Load API key
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


# Create embeddings
def create_embedding(texts):
    response = ollama.embed(
        model="bge-m3",
        input=texts
    )
    return response["embeddings"]


# Check if embeddings already exist
if os.path.exists("embeddings.pkl"):

    df = pd.read_pickle("embeddings.pkl")
    print("Existing embeddings loaded successfully!")

else:

    all_chunks = []

    json_files = sorted(os.listdir("JSON"))

    for json_file in json_files:
        if json_file.endswith(".json"):
            with open(f"JSON/{json_file}", "r", encoding="utf-8") as f:
                data = json.load(f)
                all_chunks.extend(data["chunks"])

    df = pd.DataFrame(all_chunks)
    df["chunk_id"] = range(len(df))

    texts = df["text"].tolist()

    embeddings = []

    for i in range(0, len(texts), 32):

        batch = texts[i:i + 32]

        embeddings.extend(create_embedding(batch))

        print(f"Processed: {len(embeddings)}/{len(texts)}")

    df["embedding"] = embeddings

    df.to_pickle("embeddings.pkl")

    print("Embeddings saved successfully!")


print(df["title"].value_counts())
print("Total chunks:", len(df))


# Generate question embedding
incoming_query = input("\nAsk a question: ")

question_embedding = create_embedding([incoming_query])[0]


# Calculate cosine similarity
similarities = cosine_similarity(
    np.array(df["embedding"].tolist()),
    [question_embedding]
).flatten()

df["similarity"] = similarities


# Retrieve top 5 relevant chunks
top_results = df.nlargest(5, "similarity")


# Create prompt
prompt = f"""
You are an AI teaching assistant for a Python
and Computer Science course.

The following lecture chunks contain the lecture
number, title, start time, end time and text.

Lecture chunks:
{top_results[["number", "title", "start", "end", "text"]].to_json(orient="records")}

User question:
{incoming_query}

Answer the question using the provided lecture content.

Instructions:
- Explain the answer clearly.
- Mention the relevant lecture number and title.
- Provide the exact timestamps from the chunks.
- Display timestamps in HH:MM:SS format.
- If the topic is not covered in the provided content,
  say that it could not be found.
- Do not invent information or timestamps.
"""


# Generate answer using Groq
print("\nGenerating answer...\n")

completion = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

answer = completion.choices[0].message.content

print("\nAI Teaching Assistant:\n")
print(answer)

with open("response.txt", "w", encoding="utf-8") as f:
    f.write(answer)

print("Response saved successfully!")
