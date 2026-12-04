from fastapi import HTTPException, FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

from models import ChatRequest
from main import chat

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Portfolio Chatbot API is running!"}

@app.post("/chat")
def chat_endpoint(req:ChatRequest):
    return StreamingResponse(
        chat(req.message,req.session_id),
        media_type="text/plain"
    )


@app.get("/health")
def health_check():

    try:
        return {"status": "healthy"}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Backend error"
        )



