# integrator.py

from __future__ import annotations

import numpy as np


class EulerIntegrator:

    @staticmethod
    def step(
        field: np.ndarray,
        derivative: np.ndarray,
        dt: float
    ) -> np.ndarray:

        return field + derivative * dt


class RK4Integrator:

    @staticmethod
    def step(
        field,
        derivative_function,
        dt
    ):

        k1 = derivative_function(field)

        k2 = derivative_function(
            field + 0.5 * dt * k1
        )

        k3 = derivative_function(
            field + 0.5 * dt * k2
        )

        k4 = derivative_function(
            field + dt * k3
        )

        return (
            field
            + (dt / 6.0)
            * (k1 + 2*k2 + 2*k3 + k4)
        )