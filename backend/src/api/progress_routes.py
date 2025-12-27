from fastapi import APIRouter, HTTPException
from src.models.user_progress import UserProgress
from src.services.progress_service import ProgressService

router = APIRouter()
progress_service = ProgressService()


@router.get("/users/{user_id}/progress", response_model=UserProgress)
async def get_user_progress(user_id: str):
    """Retrieve user's learning progress"""
    progress = await progress_service.get_progress_by_user_id(user_id)
    if not progress:
        # Create a default progress record if it doesn't exist
        from uuid import uuid4
        new_progress = UserProgress(
            id=str(uuid4()),
            user_id=user_id,
            completed_content=[],
            completed_simulations=[],
            ai_interactions=[],
            progress_percentage=0.0
        )
        progress = await progress_service.create_progress(new_progress)
    return progress


@router.post("/users/{user_id}/progress")
async def update_user_progress(user_id: str, content_id: str = None, status: str = None):
    """Update user's progress"""
    if status == "completed" and content_id:
        updated_progress = await progress_service.add_completed_content(user_id, content_id)
        if not updated_progress:
            # Create a new progress record if it doesn't exist
            from uuid import uuid4
            new_progress = UserProgress(
                id=str(uuid4()),
                user_id=user_id,
                completed_content=[content_id],
                completed_simulations=[],
                ai_interactions=[],
                progress_percentage=2.0  # Starting progress
            )
            await progress_service.create_progress(new_progress)
        return {"success": True}
    else:
        raise HTTPException(status_code=400, detail="Invalid request parameters")