from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from agent.drive_agent import drive_chat

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    history: list = []


@app.get("/")
def home():
    return {"message": "AI Drive Agent Running"}


@app.post("/chat")
def chat(request: ChatRequest):
    response = drive_chat(request.message, request.history)

    return response