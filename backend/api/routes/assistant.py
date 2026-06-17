from fastapi import APIRouter
from pydantic import BaseModel
from services.ai_agent import run_agent

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    agent_id: str = "default"

class ChatResponse(BaseModel):
    response: str
    citations: list[str] = []

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    # Run the LangGraph agent
    response_content = await run_agent(request.message)
    
    return ChatResponse(
        response=response_content,
        citations=["[1] GraphRAG DB"]
    )
