import os
from collections import deque
from threading import Lock
from time import monotonic

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from lecture_rag import generate_answer

app = FastAPI(title="AI Teaching Assistant")

origins = os.getenv(
    "FRONTEND_URL", "http://localhost:5173"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

requests = deque()
lock = Lock()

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
    with lock:
        now = monotonic()

        while requests and now - requests[0] >= 86400:
            requests.popleft()

        if len(requests) >= 100:
            raise HTTPException(429, "Daily demo limit reached")

        if sum(now - t < 60 for t in requests) >= 5:
            raise HTTPException(429, "Please try again in a minute")

        requests.append(now)

    try:
        return generate_answer(request.question)

    except Exception as e:
        print(
            "AI service error:",
            type(e).__name__,
            "Status:",
           getattr(e, "code", getattr(e, "status_code", None)),
           "Reason:",
           getattr(e, "status", None),
            flush=True
        )

        raise HTTPException(
            status_code=503,
            detail="AI service temporarily unavailable"
        )