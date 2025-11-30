from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from ai_handler import AIHandler
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Park-Pro AI Service", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize AI Handler
ai_handler = AIHandler()

class ProcessRequest(BaseModel):
    text: str

class ChatRequest(BaseModel):
    text: str
    session_id: str
    token: str = ""

class ProcessIntentRequest(BaseModel):
    intent: dict

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "AI Service is running"}

@app.post("/process")
def process_text(request: ProcessRequest):
    result = ai_handler.process_text(request.text)
    return result

@app.post("/chat")
def chat(request: ChatRequest):
    logging.info(f"Received chat request: text='{request.text}', session_id='{request.session_id}', token='{request.token[:10]}...'")
    try:
        result = ai_handler.process_text(request.text, request.session_id, request.token)
        logging.info(f"AI result: {result}")
        return result
    except Exception as e:
        logging.error(f"Error processing chat request: {str(e)}")
        return {"response": "Sorry, I couldn't process that.", "action": None, "screen": None, "params": {}, "entities": {}}

@app.post("/process_intent")
def process_intent(request: ProcessIntentRequest):
    result = ai_handler.model.proxy_to_backend(request.intent)
    return result
