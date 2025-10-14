from fastapi import APIRouter, HTTPException
from models.chat_schemas import ChatRequest, ChatResponse
from services.llm_service import query_llm

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat_with_llm(request: ChatRequest):
    try:
        llm_response = query_llm(request.message)
        return ChatResponse(response=llm_response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

