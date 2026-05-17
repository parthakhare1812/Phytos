# fluid_solver.py

from __future__ import annotations

"""
Phytos Differential Fluid Ecosystem
==================================

High-performance PDE-based fluid simulation engine.

Features:
---------
- Diffusion simulation
- Semi-Lagrangian advection
- Gradient flow mechanics
- Velocity field generation
- Nutrient transport
- Viscosity damping
- Fully Numba compatible
- Scientific-computing architecture

Core Equation:
---------------
∂C/∂t = D∇²C − v·∇C − λC + S

Where:
    C = concentration field
    D = diffusion coefficient
    v = velocity field
    λ = decay constant
    S = nutrient sources
"""

import numpy as np

from numba import njit

from typing import Tuple


# ============================================================
# LAPLACIAN OPERATOR
# ============================================================

@njit(cache=True, fastmath=True)
def compute_laplacian(
    field: np.ndarray
) -> np.ndarray:

    """
    Compute 2D Laplacian using
    finite-difference approximation.
    """

    height, width = field.shape

    result = np.zeros_like(field)

    for y in range(height):

        for x in range(width):

            up = field[(y - 1) % height, x]

            down = field[(y + 1) % height, x]

            left = field[y, (x - 1) % width]

            right = field[y, (x + 1) % width]

            center = field[y, x]

            result[y, x] = (
                up
                + down
                + left
                + right
                - 4.0 * center
            )

    return result


# ============================================================
# GRADIENT OPERATOR
# ============================================================

@njit(cache=True, fastmath=True)
def compute_gradient(
    field: np.ndarray
) -> Tuple[np.ndarray, np.ndarray]:

    """
    Compute central-difference gradients.
    """

    height, width = field.shape

    gx = np.zeros_like(field)

    gy = np.zeros_like(field)

    for y in range(height):

        for x in range(width):

            left = field[
                y,
                (x - 1) % width
            ]

            right = field[
                y,
                (x + 1) % width
            ]

            up = field[
                (y - 1) % height,
                x
            ]

            down = field[
                (y + 1) % height,
                x
            ]

            gx[y, x] = (
                right - left
            ) * 0.5

            gy[y, x] = (
                down - up
            ) * 0.5

    return gx, gy


# ============================================================
# SEMI-LAGRANGIAN ADVECTION
# ============================================================

@njit(cache=True, fastmath=True)
def advect(
    field: np.ndarray,
    velocity_x: np.ndarray,
    velocity_y: np.ndarray,
    dt: float
) -> np.ndarray:

    """
    Semi-Lagrangian fluid advection.
    """

    height, width = field.shape

    result = np.empty_like(field)

    for y in range(height):

        for x in range(width):

            prev_x = int(
                x - velocity_x[y, x] * dt
            )

            prev_y = int(
                y - velocity_y[y, x] * dt
            )

            prev_x = max(
                0,
                min(width - 1, prev_x)
            )

            prev_y = max(
                0,
                min(height - 1, prev_y)
            )

            result[y, x] = field[
                prev_y,
                prev_x
            ]

    return result


# ============================================================
# DIFFUSION PDE SOLVER
# ============================================================

@njit(cache=True, fastmath=True)
def diffuse(
    field: np.ndarray,
    diffusion_rate: float,
    decay_rate: float,
    dt: float
) -> np.ndarray:

    """
    Explicit Euler diffusion solver.
    """

    laplacian = compute_laplacian(field)

    field += (
        diffusion_rate
        * laplacian
        * dt
    )

    field -= (
        decay_rate
        * field
        * dt
    )

    return field


# ============================================================
# VISCOSITY
# ============================================================

@njit(cache=True, fastmath=True)
def apply_viscosity(
    velocity_x: np.ndarray,
    velocity_y: np.ndarray,
    viscosity: float,
    dt: float
):

    """
    Apply fluid damping.
    """

    damping = 1.0 - viscosity * dt

    velocity_x *= damping

    velocity_y *= damping

    return velocity_x, velocity_y


# ============================================================
# SOURCE INJECTION
# ============================================================

@njit(cache=True, fastmath=True)
def inject_source(
    field: np.ndarray,
    x: int,
    y: int,
    radius: int,
    strength: float
):

    """
    Inject radial nutrient source.
    """

    height, width = field.shape

    radius_sq = radius * radius

    for iy in range(-radius, radius + 1):

        for ix in range(-radius, radius + 1):

            nx = x + ix

            ny = y + iy

            if nx < 0 or nx >= width:
                continue

            if ny < 0 or ny >= height:
                continue

            dist_sq = (
                ix * ix
                + iy * iy
            )

            if dist_sq <= radius_sq:

                falloff = (
                    1.0
                    - dist_sq
                    / (radius_sq + 1e-6)
                )

                field[ny, nx] += (
                    strength * falloff
                )


# ============================================================
# VELOCITY FIELD GENERATION
# ============================================================

@njit(cache=True, fastmath=True)
def generate_velocity_field(
    field: np.ndarray,
    force_scale: float
):

    """
    Generate velocity vectors from
    nutrient gradients.
    """

    gx, gy = compute_gradient(field)

    velocity_x = gx * force_scale

    velocity_y = gy * force_scale

    return velocity_x, velocity_y


# ============================================================
# MAIN FLUID SOLVER
# ============================================================

class FluidSolver:

    """
    Main fluid simulation manager.
    """

    def __init__(
        self,
        width: int,
        height: int,
        diffusion_rate: float = 0.18,
        decay_rate: float = 0.001,
        viscosity: float = 0.02,
        dt: float = 1.0
    ) -> None:

        self.width = width

        self.height = height

        self.diffusion_rate = diffusion_rate

        self.decay_rate = decay_rate

        self.viscosity = viscosity

        self.dt = dt

        self.field = np.zeros(
            (height, width),
            dtype=np.float32
        )

        self.velocity_x = np.zeros_like(
            self.field
        )

        self.velocity_y = np.zeros_like(
            self.field
        )

    # ========================================================

    def step(self) -> None:

        """
        Advance simulation by one timestep.
        """

        self.velocity_x, self.velocity_y = (
            generate_velocity_field(
                self.field,
                force_scale=0.05
            )
        )

        self.velocity_x, self.velocity_y = (
            apply_viscosity(
                self.velocity_x,
                self.velocity_y,
                self.viscosity,
                self.dt
            )
        )

        self.field = advect(
            self.field,
            self.velocity_x,
            self.velocity_y,
            self.dt
        )

        self.field = diffuse(
            self.field,
            self.diffusion_rate,
            self.decay_rate,
            self.dt
        )

        np.clip(
            self.field,
            0.0,
            1000.0,
            out=self.field
        )

    # ========================================================

    def add_source(
        self,
        x: int,
        y: int,
        radius: int = 8,
        strength: float = 25.0
    ) -> None:

        """
        Add nutrient source to field.
        """

        inject_source(
            self.field,
            x,
            y,
            radius,
            strength
        )

    # ========================================================

    def clear(self) -> None:

        """
        Reset simulation state.
        """

        self.field.fill(0.0)

        self.velocity_x.fill(0.0)

        self.velocity_y.fill(0.0)

    # ========================================================

    def get_field(self) -> np.ndarray:

        return self.field

    # ========================================================

    def get_velocity(self):

        return (
            self.velocity_x,
            self.velocity_y
        )