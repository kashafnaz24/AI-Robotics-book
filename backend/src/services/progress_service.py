from typing import List, Optional
from src.models.user_progress import UserProgress


class ProgressService:
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.user_progress: List[UserProgress] = []

    async def create_progress(self, progress: UserProgress) -> UserProgress:
        """Create a new user progress record"""
        self.user_progress.append(progress)
        return progress

    async def get_progress_by_user_id(self, user_id: str) -> Optional[UserProgress]:
        """Retrieve progress by user ID"""
        for progress in self.user_progress:
            if progress.user_id == user_id:
                return progress
        return None

    async def update_progress(self, user_id: str, updated_progress: UserProgress) -> Optional[UserProgress]:
        """Update an existing progress record"""
        for i, progress in enumerate(self.user_progress):
            if progress.user_id == user_id:
                self.user_progress[i] = updated_progress
                return updated_progress
        return None

    async def add_completed_content(self, user_id: str, content_id: str) -> Optional[UserProgress]:
        """Add a completed content to user's progress"""
        progress = await self.get_progress_by_user_id(user_id)
        if progress:
            if content_id not in progress.completed_content:
                progress.completed_content.append(content_id)
                # Update progress percentage based on completed content
                # This is a simplified calculation
                progress.progress_percentage = min(100.0, len(progress.completed_content) * 100.0 / 50)  # Assuming 50 total contents
            return await self.update_progress(user_id, progress)
        return None

    async def add_completed_simulation(self, user_id: str, simulation_id: str) -> Optional[UserProgress]:
        """Add a completed simulation to user's progress"""
        progress = await self.get_progress_by_user_id(user_id)
        if progress:
            if simulation_id not in progress.completed_simulations:
                progress.completed_simulations.append(simulation_id)
            return await self.update_progress(user_id, progress)
        return None

    async def add_ai_interaction(self, user_id: str, interaction_data: dict) -> Optional[UserProgress]:
        """Add an AI interaction to user's progress"""
        progress = await self.get_progress_by_user_id(user_id)
        if progress:
            progress.ai_interactions.append(interaction_data)
            return await self.update_progress(user_id, progress)
        return None