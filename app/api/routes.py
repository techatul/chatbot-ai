# app/api/routes.py
from fastapi import APIRouter
from app.schema.request import ChatRequest
from app.services.rag import get_answer
from app.services.memory import update_memory
from app.services.streaming import stream_response

router = APIRouter()

@router.post("/chat")
def chat(req: ChatRequest):
    result = get_answer(req.question)
    update_memory(req.session_id, req.question, result["answer"])
    return result


@router.post("/chat/stream")
def chat_stream(req: ChatRequest):
    result = get_answer(req.question)
    return stream_response(result["answer"])