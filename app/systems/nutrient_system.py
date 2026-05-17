# nutrient_system.py

from __future__ import annotations

import numpy as np
import random


class NutrientSystem:

    """
    Handles nutrient generation,
    depletion, and dynamic injection.
    """

    def __init__(self):

        self.spawn_rate = 5

        self.source_strength = 25.0

        self.max_sources = 10

    def inject(
        self,
        field: np.ndarray
    ) -> None:

        h, w = field.shape

        for _ in range(self.spawn_rate):

            x = random.randint(0, w - 1)
            y = random.randint(0, h - 1)

            radius = random.randint(3, 10)

            self.create_source(
                field,
                x,
                y,
                radius
            )

    def create_source(
        self,
        field: np.ndarray,
        x: int,
        y: int,
        radius: int
    ) -> None:

        h, w = field.shape

        yy, xx = np.ogrid[:h, :w]

        mask = (
            (xx - x) ** 2
            + (yy - y) ** 2
        ) <= radius ** 2

        field[mask] += self.source_strength