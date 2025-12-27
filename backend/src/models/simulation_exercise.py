from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
from enum import Enum


class PlatformEnum(str, Enum):
    ros2 = "ros2"
    gazebo = "gazebo"
    unity = "unity"
    nvidia_isaac = "nvidia-isaac"


class DifficultyEnum(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"


class SimulationExerciseCodeExample(BaseModel):
    language: str  # e.g., "python", "c++", "urdf", "gazebo", etc.
    description: str
    code: str
    explanation: str = ""


class SimulationExercise(BaseModel):
    id: str
    title: str
    description: str
    platform: PlatformEnum  # enum (ros2, gazebo, unity, nvidia-isaac)
    difficulty: DifficultyEnum  # enum (beginner, intermediate, advanced)
    instructions: str
    code_examples: List[SimulationExerciseCodeExample] = []
    expected_outcomes: List[str] = []
    prerequisites: List[str] = []
    resources: List[str] = []  # links to additional resources
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()