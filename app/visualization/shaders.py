# shaders.py

from __future__ import annotations

import numpy as np


class ShaderEffects:

    """
    Software-based visual effects
    pipeline for fluid rendering.
    """

    @staticmethod
    def bloom(
        field: np.ndarray,
        intensity: float = 1.5
    ) -> np.ndarray:

        result = np.clip(
            field * intensity,
            0,
            255
        )

        return result

    @staticmethod
    def pulse(
        field: np.ndarray,
        time: float
    ) -> np.ndarray:

        modulation = (
            np.sin(time) * 0.5 + 1.0
        )

        return field * modulation

    @staticmethod
    def contrast(
        field: np.ndarray,
        factor: float = 1.2
    ) -> np.ndarray:

        mean = np.mean(field)

        return np.clip(
            (field - mean) * factor + mean,
            0,
            255
        )