from typing import Dict, Any, List, Optional
from pydantic import BaseModel


class LanguageComponent(BaseModel):
    id: str
    name: str
    type: str  # e.g., "nlp_model", "intent_classifier", "response_generator"
    parameters: Dict[str, Any]
    capabilities: List[str]  # e.g., ["question_answering", "intent_recognition", "summarization"]
    model_path: Optional[str] = None
    supported_languages: List[str] = ["en"]  # e.g., ["en", "de", "fr"]
    max_input_length: Optional[int] = None
    max_output_length: Optional[int] = None