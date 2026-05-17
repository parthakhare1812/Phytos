# organism.py

from __future__ import annotations

import numpy as np
import random

from app.core.genome import Genome
from app.core.gradients import compute_gradient


class Organism:

    def __init__(self):

        self.x = random.randint(0, 255)
        self.y = random.randint(0, 255)

        self.energy = 10.0

        self.radius = 3

        self.alive = True

        self.age = 0

        self.genome = Genome.random()

    def absorb(
        self,
        field: np.ndarray
    ) -> None:

        nutrient = field[self.y, self.x]

        absorbed = (
            nutrient
            * self.genome.absorption_rate
            * 0.01
        )

        self.energy += absorbed

        field[self.y, self.x] *= 0.95

    def move(
        self,
        field: np.ndarray
    ) -> None:

        gx, gy = compute_gradient(field)

        dx = (
            gx[self.y, self.x]
            * self.genome.gradient_response
        )

        dy = (
            gy[self.y, self.x]
            * self.genome.gradient_response
        )

        self.x += int(dx)
        self.y += int(dy)

        self.x = np.clip(self.x, 0, 255)
        self.y = np.clip(self.y, 0, 255)

    def metabolize(self) -> None:

        cost = (
            0.01
            * self.genome.mobility
        )

        self.energy -= cost

        if self.energy <= 0:
            self.alive = False

    def update(
        self,
        field: np.ndarray
    ) -> None:

        self.absorb(field)

        self.move(field)

        self.metabolize()

        self.age += 1

    def clone(self):

        clone = Organism()

        clone.x = self.x
        clone.y = self.y

        clone.genome = self.genome

        return clone