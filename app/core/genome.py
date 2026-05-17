# genome.py

from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass
class Genome:

    mobility: float
    absorption_rate: float
    sensory_radius: float
    metabolic_efficiency: float
    gradient_response: float

    @classmethod
    def random(cls):

        return cls(
            mobility=random.uniform(0.5, 3.0),
            absorption_rate=random.uniform(0.1, 2.0),
            sensory_radius=random.uniform(1.0, 10.0),
            metabolic_efficiency=random.uniform(0.5, 1.5),
            gradient_response=random.uniform(0.1, 5.0)
        )

    def mutate(
        self,
        mutation_rate: float
    ) -> None:

        self.mobility += random.uniform(
            -mutation_rate,
            mutation_rate
        )

        self.absorption_rate += random.uniform(
            -mutation_rate,
            mutation_rate
        )

        self.sensory_radius += random.uniform(
            -mutation_rate,
            mutation_rate
        )

        self.metabolic_efficiency += random.uniform(
            -mutation_rate,
            mutation_rate
        )

        self.gradient_response += random.uniform(
            -mutation_rate,
            mutation_rate
        )