import numpy as np
from .models import MotionTemplate, DriveCommand
from .coupling import CouplingMapper


class CooperativePlanner:
    def __init__(self, mapper: CouplingMapper) -> None:
        self.mapper = mapper

    def plan(self, template: MotionTemplate) -> DriveCommand:
        theta_target = np.array([
            template.thumb_angle_deg,
            template.finger_angle_deg,
            template.finger_angle_deg,
            template.finger_angle_deg,
            template.finger_angle_deg,
        ], dtype=float)
        drive = self.mapper.solve_drive(theta_target)
        drive = np.clip(drive, 0, 90)
        pwm_1 = int(np.clip(1100 + drive[0] / 90 * 800, 1100, 1900))
        pwm_2 = int(np.clip(1100 + drive[1] / 90 * 800, 1100, 1900))
        return DriveCommand(float(drive[0]), float(drive[1]), pwm_1, pwm_2)
