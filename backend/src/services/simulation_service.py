from typing import List, Optional
from src.models.simulation_exercise import SimulationExercise


class SimulationService:
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.simulations: List[SimulationExercise] = []

    async def create_simulation(self, simulation: SimulationExercise) -> SimulationExercise:
        """Create a new simulation exercise"""
        self.simulations.append(simulation)
        return simulation

    async def get_simulation_by_id(self, simulation_id: str) -> Optional[SimulationExercise]:
        """Retrieve a specific simulation by ID"""
        for simulation in self.simulations:
            if simulation.id == simulation_id:
                return simulation
        return None

    async def get_simulations_by_platform(self, platform: str) -> List[SimulationExercise]:
        """Retrieve simulations by platform (ros2, gazebo, unity, nvidia-isaac)"""
        return [sim for sim in self.simulations if sim.platform == platform]

    async def get_simulations_by_difficulty(self, difficulty: str) -> List[SimulationExercise]:
        """Retrieve simulations by difficulty (beginner, intermediate, advanced)"""
        return [sim for sim in self.simulations if sim.difficulty == difficulty]

    async def get_all_simulations(self) -> List[SimulationExercise]:
        """Retrieve all simulations"""
        return self.simulations

    async def update_simulation(self, simulation_id: str, updated_simulation: SimulationExercise) -> Optional[SimulationExercise]:
        """Update an existing simulation"""
        for i, simulation in enumerate(self.simulations):
            if simulation.id == simulation_id:
                self.simulations[i] = updated_simulation
                return updated_simulation
        return None

    async def delete_simulation(self, simulation_id: str) -> bool:
        """Delete a simulation by ID"""
        for i, simulation in enumerate(self.simulations):
            if simulation.id == simulation_id:
                del self.simulations[i]
                return True
        return False