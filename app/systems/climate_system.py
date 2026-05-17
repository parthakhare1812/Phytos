# climate_system.py

from __future__ import annotations

import random
import numpy as np


class ClimateSystem:

    """
    Dynamic environmental system that alters
    ecosystem conditions over time.

    Simulates:
    - Fluid viscosity fluctuations
    - Nutrient storms
    - Environmental decay spikes
    - Chaotic diffusion behavior
    """

    def __init__(self):

        self.viscosity = 1.0

        self.temperature = 1.0

        self.storm_probability = 0.002

        self.decay_multiplier = 1.0

    def update(
        self,
        field: np.ndarray
    ) -> None:

        self.random_temperature_shift()

        self.random_viscosity_shift()

        self.random_decay_shift()

        self.generate_storm(field)

    def random_temperature_shift(self):

        self.temperature += random.uniform(
            -0.01,
            0.01
        )

        self.temperature = np.clip(
            self.temperature,
            0.5,
            2.0
        )

    def random_viscosity_shift(self):

        self.viscosity += random.uniform(
            -0.005,
            0.005
        )

        self.viscosity = np.clip(
            self.viscosity,
            0.5,
            3.0
        )

    def random_decay_shift(self):

        self.decay_multiplier += random.uniform(
            -0.01,
            0.01
        )

        self.decay_multiplier = np.clip(
            self.decay_multiplier,
            0.5,
            2.0
        )

    def generate_storm(
        self,
        field: np.ndarray
    ) -> None:

        if random.random() < self.storm_probability:

            h, w = field.shape

            x = random.randint(0, w - 1)
            y = random.randint(0, h - 1)

            radius = random.randint(10, 40)

            yy, xx = np.ogrid[:h, :w]

            mask = (
                (xx - x) ** 2
                + (yy - y) ** 2
            ) <= radius ** 2

            field[mask] *= random.uniform(
                1.5,
                4.0
            )