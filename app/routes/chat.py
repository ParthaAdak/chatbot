from fastapi import APIRouter, Request
from app.services.llm import ask_llm  # Function that calls LLM

router = APIRouter()

@router.post("/ask")
async def ask(request: Request):
    data = await request.json()
    message = data.get("message", "")
    if not message:
        return {"reply": "⚠️ No message provided."}

    # Call LLM service
    reply = await ask_llm(message)
    return {"reply": reply}
