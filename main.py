from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Docker Demo API")


class MessageRequest(BaseModel):
    name: str
    message: str


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "FastAPI app is running inside Docker container"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/chat")
def chat(req: MessageRequest):
    return {
        "reply": f"Hello {req.name}, you said: {req.message}"
    }
