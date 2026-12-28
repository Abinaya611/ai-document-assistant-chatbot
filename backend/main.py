import os
from dotenv import load_dotenv
from groq import Groq
import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware




load_dotenv() #Loads API key from .env

api_key = os.getenv("GROQ_API_KEY")
# client object prepares the communication setup b/w our python application and Groq
client = Groq(api_key=api_key)


def stream_llm(messages):
    stream = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[msg.model_dump() for msg in messages],
        stream=True,
    )
    for chunk in stream:
        token = chunk.choices[0].delta.content
        if token:                                   # some chunks have no text
            yield f"data: {json.dumps(token)}\n\n"  #data: is part of the Server-Sent Events (SSE) format.
    yield "data: [DONE]\n\n"


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow request from any origin
    allow_methods=["*"],  # allow http methods like get, post
    allow_headers=["*"],
)


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]


@app.post("/chat/stream")
def chat_stream(request: ChatRequest):
    def event_generator():
        try:
            yield from stream_llm(request.messages)
        except Exception as e:
            print("LLM Error:", e)
            yield "event: error\ndata: LLM service failed\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")


@app.get("/")
def home():
    return {
        "message": "Hello from my Backend"
    }

 
