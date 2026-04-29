import numpy as np


class CouplingMapper:
    """Two-actuator to five-finger coupling mapper: theta = M u."""

    def __init__(self) -> None:
        self.M = np.array([
            [0.7, 0.3],
            [0.2, 0.8],
            [0.2, 0.75],
            [0.25, 0.7],
            [0.3, 0.65],
        ], dtype=float)

    def map_to_pose(self, u: np.ndarray) -> np.ndarray:
        return self.M @ u

    def solve_drive(self, theta_target: np.ndarray) -> np.ndarray:
        return np.linalg.pinv(self.M) @ theta_target

    def update_matrix(self, measured_theta: np.ndarray, drive_u: np.ndarray, lr: float = 0.005) -> None:
        pred = self.M @ drive_u
        err = (measured_theta - pred).reshape(-1, 1)
        grad = err @ drive_u.reshape(1, -1)
        self.M += lr * grad
