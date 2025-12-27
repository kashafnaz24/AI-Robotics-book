from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from src.services.ai_chat_service import AIChatService

router = APIRouter()
ai_service = AIChatService()


@router.post("/ai/query")
async def ai_query(request: Dict[str, Any]):
    """Process natural language queries about robotics content"""
    query = request.get("query")
    context = request.get("context", "")
    user_id = request.get("user_id", "")

    if not query:
        raise HTTPException(status_code=400, detail="Query is required")

    result = await ai_service.query(query, context)

    # In a real implementation, you might want to log the interaction
    # await log_ai_interaction(user_id, query, result["response"])

    return result


@router.post("/ai/explain")
async def explain_topic(request: Dict[str, Any]):
    """Generate an explanation for a specific robotics topic"""
    topic = request.get("topic")
    difficulty = request.get("difficulty", "intermediate")

    if not topic:
        raise HTTPException(status_code=400, detail="Topic is required")

    explanation = await ai_service.generate_explanation(topic, difficulty)

    return {
        "topic": topic,
        "difficulty": difficulty,
        "explanation": explanation
    }