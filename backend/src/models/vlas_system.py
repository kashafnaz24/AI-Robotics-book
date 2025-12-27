from datetime import datetime
from typing import Dict, Any, List, Optional
from pydantic import BaseModel


class VisionLanguageActionSystem(BaseModel):
    id: str
    name: str
    description: str
    vision_components: Dict[str, Any]  # camera specs, detection models, etc.
    language_components: Dict[str, Any]  # NLP models, understanding capabilities, etc.
    action_components: Dict[str, Any]  # control systems, actuators, etc.
    integration_points: List[Dict[str, Any]] = []  # how components connect with detailed configuration
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

    def add_integration_point(self, source_component: str, target_component: str, data_type: str, config: Dict[str, Any] = None):
        """Add an integration point between components"""
        integration_point = {
            "source": source_component,
            "target": target_component,
            "data_type": data_type,
            "config": config or {},
            "connected": True
        }
        self.integration_points.append(integration_point)