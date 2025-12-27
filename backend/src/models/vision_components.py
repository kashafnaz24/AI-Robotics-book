from typing import Dict, Any, List, Optional
from pydantic import BaseModel


class VisionComponent(BaseModel):
    id: str
    name: str
    type: str  # e.g., "camera", "lidar", "depth_sensor", "object_detector"
    parameters: Dict[str, Any]
    capabilities: List[str]  # e.g., ["object_detection", "pose_estimation", "depth_mapping"]
    calibration_data: Optional[Dict[str, Any]] = None
    model_path: Optional[str] = None
    input_resolution: Optional[str] = None  # e.g., "640x480"
    frame_rate: Optional[int] = None  # fps