import chromadb
import ollama

# Connect to existing database
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection(
    name="lecture_chunks"
)

# Take user question
question = input("Ask a question: ")

# Generate question embedding
response = ollama.embed(
    model="bge-m3",
    input=question
)

question_embedding = response["embeddings"][0]

# Search relevant chunks
results = collection.query(
    query_embeddings=[question_embedding],
    n_results=5
)

for i in range(len(results["ids"][0])):

    document = results["documents"][0][i]
    metadata = results["metadatas"][0][i]
    distance = results["distances"][0][i]

    print(f"\nResult {i + 1}")
    print("Lecture:", metadata["title"])
    print("Start:", metadata["start"])
    print("End:", metadata["end"])
    print("Text:", document)
    print("Similarity:", round(1 - distance, 4))