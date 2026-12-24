# RAG-Based AI Teaching Assistant

An AI-powered teaching assistant that enables students to ask questions about recorded video lectures and receive context-aware answers with relevant lecture references and timestamps using Retrieval-Augmented Generation (RAG).

## Features

- Audio extraction from video lectures using FFmpeg.
- Automatic speech-to-text transcription using OpenAI Whisper.
- Lecture segmentation with timestamp-based text chunks.
- Semantic embeddings using BGE-M3 through Ollama.
- Relevant context retrieval using cosine similarity.
- AI-generated answers using Groq and GPT-OSS-20B.
- Lecture references with timestamps.
- Automatic response storage in a text file.
- Persistent embedding storage to avoid redundant computation.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| FFmpeg | Audio extraction |
| Whisper | Speech-to-text transcription |
| Ollama | Local embedding model execution |
| BGE-M3 | Text embeddings |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Cosine similarity |
| Groq API | LLM inference |
| GPT-OSS-20B | Answer generation |
| Pickle | Persistent embedding storage |
| JSON | Lecture metadata and chunks |

## How It Works

1. Extract audio from recorded video lectures.
2. Convert audio into text using Whisper.
3. Generate timestamp-based lecture chunks.
4. Convert text chunks into vector embeddings.
5. Store embeddings for future retrieval.
6. Convert the user's question into an embedding.
7. Retrieve the five most relevant lecture chunks using cosine similarity.
8. Construct a context-aware prompt.
9. Generate an answer using GPT-OSS-20B.
10. Display and save the response with lecture references.

## Current Implementation

- Indexed lectures: 2
- Processed text chunks: 1,203
- Embedding dimensions: 1,024
- Retrieval method: Cosine similarity
- Retrieved chunks per query: 5
- Interface: Command-line interface

## Future Enhancements

- FastAPI backend integration.
- Interactive chatbot interface.
- Clickable video timestamps.
- Conversation history and memory.
- Improved chunking and retrieval accuracy.
- Support for multiple courses.
- Vector database integration.
- Cloud deployment.

## Project Status

Functional RAG prototype completed. Further development and testing are in progress.

## Author

**Kunal Verma**

Computer Science Engineering Student | AI, Machine Learning and Data Science Enthusiast