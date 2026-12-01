
from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.llm_service import generate_response

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(request: ChatRequest):
    answer = generate_response(request.message)

    return {
        "question": request.message,
        "answer": answer
    }
