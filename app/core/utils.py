# utils.py

from __future__ import annotations

import numpy as np


def normalize_field(
    field: np.ndarray
) -> np.ndarray:

    minimum = np.min(field)
    maximum = np.max(field)

    if maximum - minimum == 0:
        return field

    return (
        field - minimum
    ) / (
        maximum - minimum
    )


def clamp(
    value: float,
    minimum: float,
    maximum: float
) -> float:

    return max(
        minimum,
        min(value, maximum)
    )