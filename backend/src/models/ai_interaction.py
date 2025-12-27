from datetime import datetime
from typing import Dict, Any, Optional
from pydantic import BaseModel


class AIInteraction(BaseModel):
    id: str
    user_query: str
    ai_response: str
    context: Dict[str, Any]  # current textbook section, user progress, etc.
    feedback: Optional[Dict[str, Any]] = None  # user rating, helpfulness, etc.
    timestamp: datetime = datetime.now()