from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel


class UserProgress(BaseModel):
    id: str
    user_id: str
    completed_content: List[str] = []
    completed_simulations: List[str] = []
    simulation_attempts: List[Dict[str, Any]] = []  # tracking attempts for each simulation
    ai_interactions: List[Dict[str, Any]] = []  # questions asked, responses received
    current_level: Optional[str] = None  # enum (foundational, intermediate, advanced)
    progress_percentage: float = 0.0
    last_accessed: Optional[datetime] = None
    created_at: datetime = datetime.now()

    def add_simulation_attempt(self, simulation_id: str, success: bool, duration: float, score: Optional[float] = None):
        """Add a simulation attempt to the user's progress"""
        attempt = {
            "simulation_id": simulation_id,
            "timestamp": datetime.now(),
            "success": success,
            "duration": duration,  # in seconds
            "score": score
        }
        self.simulation_attempts.append(attempt)

    def get_simulation_success_rate(self, simulation_id: str = None) -> float:
        """Get the success rate for a specific simulation or overall"""
        attempts = self.simulation_attempts
        if simulation_id:
            attempts = [a for a in attempts if a["simulation_id"] == simulation_id]

        if not attempts:
            return 0.0

        successful_attempts = [a for a in attempts if a["success"]]
        return len(successful_attempts) / len(attempts)