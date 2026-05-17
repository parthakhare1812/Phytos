# physics.py

from __future__ import annotations

import numpy as np


def distance(
    x1: float,
    y1: float,
    x2: float,
    y2: float
) -> float:

    return np.sqrt(
        (x2 - x1) ** 2
        + (y2 - y1) ** 2
    )


def normalize_vector(
    x: float,
    y: float
):

    magnitude = np.sqrt(
        x * x + y * y
    )

    if magnitude == 0:
        return 0.0, 0.0

    return (
        x / magnitude,
        y / magnitude
    )