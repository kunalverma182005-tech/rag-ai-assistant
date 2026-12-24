
from fastapi import FastAPI
from pydantic import BaseModel
from rag_pipeline import generate_answer
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)
VIDEO_DIR = Path(r"C:\RAG_BASED_ai\VIDEOS")

app.mount(
    "/videos",
    StaticFiles(directory=str(VIDEO_DIR)),
    name="videos"
)


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Welcome to RAG AI Teaching Assistant"
    }


@app.get("/status")
def status():
    return {
        "name": "AI Teaching Assistant",
        "version": "1.0",
        "status": "online"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    result = generate_answer(request.question)

    return {
        "question": request.question,
        "answer": result["answer"],
        "sources": result["sources"]
    }
    
@app.get("/lectures")
def get_lectures():
    return [
        {
            "number": "3",
            "title": "Lecture 3",
            "filename": "6100l-lecture-3-multi_360p_16_9.mp4"
        },
        {
            "number": "5",
            "title": "Lecture 5",
            "filename": "6100l-lecture-5-multi_360p_16_9 (1).mp4"
        }
    ]