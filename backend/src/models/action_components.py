from typing import Dict, Any, List, Optional
from pydantic import BaseModel


class ActionComponent(BaseModel):
    id: str
    name: str
    type: str  # e.g., "motor_controller", "motion_planner", "gripper_controller"
    parameters: Dict[str, Any]
    capabilities: List[str]  # e.g., ["locomotion", "manipulation", "navigation"]
    control_interface: Optional[str] = None  # e.g., "ros2", "unity", "custom"
    joint_names: List[str] = []
    max_velocity: Optional[float] = None
    max_acceleration: Optional[float] = None