from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas.chat import (ChatRequest,ChatResponse)
from app.agent.profile_loader import load_professional_profile
from app.agent.agent import answer_question
from app.services.conversation import(conversations,create_session,get_history,add_message)
import logging 
logger=logging.getLogger(__name__)
from fastapi.responses import FileResponse
from pathlib import Path

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["null"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)
profile=load_professional_profile()

@app.get("/")
def home():
    index_path = Path(__file__).resolve().parents[1] / "index.html"
    return FileResponse(index_path)
@app.post("/chat")
def chat(request:ChatRequest):
    if request.session_id is None:
        sid=create_session()
    elif request.session_id not in conversations:
        raise HTTPException(
            status_code=404,
            detail="No Session found it might have expired. Start a new session without a session_id"
        )
    else:
        sid=request.session_id
    try:
        prior_turns=get_history(sid)
    
        answer=answer_question(profile,request.question,prior_turns)
        add_message(sid,"user",request.question)
        add_message(sid,"assistant",answer)

        return ChatResponse(session_id=sid,answer=answer)
    except Exception:
         logger.exception("An error occurred while processing a chat request.")
    raise HTTPException(
        status_code=503,
        detail="The AI service is temporarily unavailable. Please try again."
        )



