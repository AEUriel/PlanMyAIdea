# TODO: implement after parser flow
from fastapi import APIRouter, HTTPException
from models.chat_schemas import ChatRequest, ChatResponse
from prompt_factory import ideation_prompt
from services.llm_service import LLMService

router = APIRouter(prefix="/mvp", tags=["MVP"])

system_message_prompt = ideation_prompt.system_prompt
llm_service = LLMService(system_prompt=system_message_prompt)

@router.post("/", response_model=ChatResponse)
def chat_with_llm(request: ChatRequest):
    # try:
    #     llm_response = llm_service.query(request.message)
    #     return ChatResponse(response=llm_response)
    # except Exception as e:
    #     raise HTTPException(status_code=500, detail=str(e))
    pass
