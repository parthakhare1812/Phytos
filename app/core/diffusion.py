# diffusion.py

from __future__ import annotations

import numpy as np
from numba import njit


@njit(cache=True)
def laplacian(
    field: np.ndarray
):

    return (
        np.roll(field, 1, axis=0)
        + np.roll(field, -1, axis=0)
        + np.roll(field, 1, axis=1)
        + np.roll(field, -1, axis=1)
        - 4 * field
    )


@njit(cache=True)
def diffuse(
    field: np.ndarray,
    diffusion_rate: float,
    dt: float
):

    return (
        field
        + diffusion_rate
        * laplacian(field)
        * dt
    )