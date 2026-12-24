
import os
import json
import chromadb
import ollama

from groq import Groq
from dotenv import load_dotenv

# Load API key
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Connect to ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection(
    name="lecture_chunks"
)


# Generate embedding
def create_embedding(text):

    response = ollama.embed(
        model="bge-m3",
        input=text
    )

    return response["embeddings"][0]


# Retrieve relevant chunks
def retrieve_chunks(question):

    question_embedding = create_embedding(question)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=5
    )

    chunks = []

    for i in range(len(results["ids"][0])):

        metadata = results["metadatas"][0][i]

        chunks.append({
            "number": metadata["number"],
            "title": metadata["title"],
            "start": metadata["start"],
            "end": metadata["end"],
            "text": results["documents"][0][i]
        })

    return chunks


# Generate AI answer
def generate_answer(question):

    chunks = retrieve_chunks(question)

    prompt = f"""
You are a friendly Python and Computer Science
teaching assistant.

Lecture content:
{json.dumps(chunks, indent=2)}

Question:
{question}

Instructions:
- Explain concepts in simple, beginner-friendly English.
- Keep the answer concise and well structured.
- Use short paragraphs and bullet points.
- Provide Python code examples only when supported
  by the lecture context.
- Avoid tables and unnecessary repetition.
- Mention relevant lecture references at the end.
- Format timestamps as HH:MM:SS without milliseconds.
- Never invent lecture references or timestamps.
- Clearly mention if the lecture context is insufficient.

Answer format:

## Explanation
Simple explanation of the concept.

## Example
Python example, if supported by the context.

## Lecture References
Relevant lecture number and timestamps.
"""

    completion = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}]
    )

    answer = completion.choices[0].message.content

    return {
        "answer": answer,
        "sources": chunks
    }