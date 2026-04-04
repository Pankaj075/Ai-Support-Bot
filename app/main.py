from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from datetime import datetime
import sys
sys.path.append(".")
from scripts.bot import get_answer

app = FastAPI()

app.mount("/static", StaticFiles(directory="frontend"), name="static")

class Message(BaseModel):
    question: str

class Feedback(BaseModel):
    question: str
    answer: str
    rating: str

@app.get("/")
def home():
    return FileResponse("frontend/index.html")

@app.post("/chat")
def chat(msg: Message):
    with open("query_log.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | {msg.question}\n")
    result = get_answer(msg.question)
    return result

@app.post("/feedback")
def feedback(fb: Feedback):
    with open("feedback_log.txt", "a", encoding="utf-8") as f:
        f.write(f"{fb.rating} | Q: {fb.question} | A: {fb.answer}\n")
    return {"status": "saved"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)