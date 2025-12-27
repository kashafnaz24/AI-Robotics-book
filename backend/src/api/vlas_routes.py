from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from src.models.vlas_system import VisionLanguageActionSystem
from src.services.vlas_service import VLASService

router = APIRouter()
vlas_service = VLASService()


@router.get("/vlas/{id}", response_model=VisionLanguageActionSystem)
async def get_vlas_system(id: str):
    """Retrieve vision-language-action system configuration"""
    system = await vlas_service.get_system_by_id(id)
    if not system:
        raise HTTPException(status_code=404, detail="VLAS system not found")
    return system


@router.post("/vlas", response_model=VisionLanguageActionSystem)
async def create_vlas_system(system: VisionLanguageActionSystem):
    """Create a new vision-language-action system"""
    return await vlas_service.create_system(system)


@router.post("/vlas/{id}/execute")
async def execute_vlas_system(id: str, request: Dict[str, Any]):
    """Execute vision-language-action system with input data"""
    system = await vlas_service.get_system_by_id(id)
    if not system:
        raise HTTPException(status_code=404, detail="VLAS system not found")

    input_data = request.get("input_data", {})
    action_type = request.get("action_type", "execute")

    result = await vlas_service.execute_system(id, input_data, action_type)

    return {
        "result": result,
        "status": "completed"
    }


@router.put("/vlas/{id}", response_model=VisionLanguageActionSystem)
async def update_vlas_system(id: str, system: VisionLanguageActionSystem):
    """Update an existing vision-language-action system"""
    updated_system = await vlas_service.update_system(id, system)
    if not updated_system:
        raise HTTPException(status_code=404, detail="VLAS system not found")
    return updated_system


@router.delete("/vlas/{id}")
async def delete_vlas_system(id: str):
    """Delete a vision-language-action system"""
    success = await vlas_service.delete_system(id)
    if not success:
        raise HTTPException(status_code=404, detail="VLAS system not found")
    return {"message": "VLAS system deleted successfully"}