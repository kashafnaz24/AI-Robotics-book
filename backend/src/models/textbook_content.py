from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


from enum import Enum


class LevelEnum(str, Enum):
    foundational = "foundational"
    intermediate = "intermediate"
    advanced = "advanced"


class CategoryEnum(str, Enum):
    theory = "theory"
    simulation = "simulation"
    implementation = "implementation"
    ai_integration = "ai-integration"


class TextbookContent(BaseModel):
    id: str
    title: str
    content: str
    level: LevelEnum  # enum (foundational, intermediate, advanced)
    category: CategoryEnum  # enum (theory, simulation, implementation, ai-integration)
    prerequisites: List[str] = []  # IDs of required content
    related_simulations: List[str] = []
    learning_objectives: List[str] = []
    duration_estimate: Optional[int] = None  # in minutes
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

    def add_prerequisite(self, content_id: str):
        """Add a prerequisite to this content"""
        if content_id not in self.prerequisites:
            self.prerequisites.append(content_id)

    def remove_prerequisite(self, content_id: str):
        """Remove a prerequisite from this content"""
        if content_id in self.prerequisites:
            self.prerequisites.remove(content_id)