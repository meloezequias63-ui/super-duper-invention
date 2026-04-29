from dataclasses import dataclass
from typing import Dict


@dataclass
class MotionTemplate:
    name: str
    thumb_angle_deg: float
    finger_angle_deg: float
    speed: float
    estimated_force_n: float


@dataclass
class DriveCommand:
    actuator_1: float
    actuator_2: float
    pwm_1: int
    pwm_2: int


@dataclass
class HandState:
    thumb_bend: float
    finger_closure: float
    tension: float
    contact: bool
    slip: bool
    stable: bool


TemplateDict = Dict[str, MotionTemplate]
