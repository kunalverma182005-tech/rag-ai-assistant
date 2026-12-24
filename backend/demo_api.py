import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from demo_rag import generate_answer

app = FastAPI(title="AI Teaching Assistant")

origins = os.getenv(
    "FRONTEND_URL", "http://localhost:5173"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)

class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=500)

@app.get("/")
def home():
    return {"message": "AI Teaching Assistant API"}

@app.get("/status")
def status():
    return {"status": "online", "mode": "portfolio-demo"}

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        return generate_answer(request.question)
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="AI service temporarily unavailable"
        )
