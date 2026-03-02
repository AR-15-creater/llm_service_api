from fastapi import APIRouter
from pydantic import BaseModel
from app.services.llm_service import generate_llm_response

router = APIRouter()


class PromptRequest(BaseModel):
    prompt: str
    temperature: float = 0.7


@router.post("/generate")
def generate(request: PromptRequest):
    return generate_llm_response(request.prompt, request.temperature)