from fastapi import APIRouter, HTTPException
from typing import List
from src.models.simulation_exercise import SimulationExercise
from src.services.simulation_service import SimulationService

router = APIRouter()
simulation_service = SimulationService()


@router.get("/simulations", response_model=List[SimulationExercise])
async def list_simulations():
    """List available simulation exercises"""
    return await simulation_service.get_all_simulations()


@router.get("/simulations/{id}", response_model=SimulationExercise)
async def get_simulation(id: str):
    """Retrieve specific simulation exercise"""
    simulation = await simulation_service.get_simulation_by_id(id)
    if not simulation:
        raise HTTPException(status_code=404, detail="Simulation not found")
    return simulation


@router.post("/simulations", response_model=SimulationExercise)
async def create_simulation(simulation: SimulationExercise):
    """Create new simulation exercise"""
    return await simulation_service.create_simulation(simulation)


@router.post("/simulations/{id}/start")
async def start_simulation(id: str):
    """Start a simulation session"""
    simulation = await simulation_service.get_simulation_by_id(id)
    if not simulation:
        raise HTTPException(status_code=404, detail="Simulation not found")

    # In a real implementation, this would start the actual simulation
    return {"session_id": f"session_{id}_{hash(id)}", "status": "running"}


@router.put("/simulations/{id}", response_model=SimulationExercise)
async def update_simulation(id: str, simulation: SimulationExercise):
    """Update existing simulation exercise"""
    updated_simulation = await simulation_service.update_simulation(id, simulation)
    if not updated_simulation:
        raise HTTPException(status_code=404, detail="Simulation not found")
    return updated_simulation


@router.delete("/simulations/{id}")
async def delete_simulation(id: str):
    """Delete simulation exercise"""
    success = await simulation_service.delete_simulation(id)
    if not success:
        raise HTTPException(status_code=404, detail="Simulation not found")
    return {"message": "Simulation deleted successfully"}