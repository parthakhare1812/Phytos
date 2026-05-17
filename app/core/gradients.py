# gradients.py

from __future__ import annotations

import numpy as np
from typing import Tuple


def compute_gradient(
    field: np.ndarray
) -> Tuple[np.ndarray, np.ndarray]:

    gy, gx = np.gradient(field)

    return gx, gy


def gradient_magnitude(
    gx: np.ndarray,
    gy: np.ndarray
) -> np.ndarray:

    return np.sqrt(gx ** 2 + gy ** 2)