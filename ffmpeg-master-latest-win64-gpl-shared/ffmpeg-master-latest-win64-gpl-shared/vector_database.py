
import chromadb
import pandas as pd

# Connect to database
client = chromadb.PersistentClient(path="./chroma_db")

# Create or access collection
collection = client.get_or_create_collection(
    name="lecture_chunks",
    metadata={"hnsw:space": "cosine"}
)

# Load existing embeddings
df = pd.read_pickle("embeddings.pkl")

# Insert records
for _, row in df.iterrows():

    collection.upsert(
        ids=[str(row["chunk_id"])],

        embeddings=[list(row["embedding"])],

        documents=[row["text"]],

        metadatas=[{
            "number": str(row["number"]),
            "title": str(row["title"]),
            "start": float(row["start"]),
            "end": float(row["end"])
        }]
    )

print("Embeddings stored successfully!")
print("Total records:", collection.count())
