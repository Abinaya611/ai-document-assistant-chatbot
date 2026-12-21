import os
from dotenv import load_dotenv
from groq import Groq
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


load_dotenv() #Loads API key from .env

api_key = os.getenv("GROQ_API_KEY")
# client object prepares the communication setup b/w our python application and Groq
client = Groq(api_key=api_key)


def ask_llm(messages):

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                # model_dump() → converts one Pydantic object into a Python dictionary.
                msg.model_dump() for msg in messages
            ]
        )

        return response.choices[0].message.content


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


@app.post("/chat")
def chat(request: ChatRequest):  # here request is a chatRequest object # ChatRequest validates the incoming json data ->Creates a ChatRequest object -> request = ChatRequest(message="How are you?")
    try:
        answer = ask_llm(request.messages)
    
    except Exception as e:
         print("LLM Error", e) #full detail stays in the server log
         raise HTTPException(status_code=502, detail="LLM service failed")
    
    return {
        "response": answer
    }


@app.get("/")
def home():
    return {
        "message": "Hello from my Backend"
    }


# print("USAGE:", response.usage)
# print("MODEL:", response.model)
# print("ROLE:", response.choices[0].message.role)
