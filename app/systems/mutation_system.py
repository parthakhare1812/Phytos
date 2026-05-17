# mutation_system.py

from __future__ import annotations

import random

from app.core.organism import Organism


class MutationSystem:

    """
    Controls genome mutations and
    evolutionary randomness.
    """

    def __init__(
        self,
        mutation_probability: float = 0.1
    ):

        self.mutation_probability = (
            mutation_probability
        )

    def mutate(
        self,
        organism: Organism
    ) -> None:

        if random.random() > self.mutation_probability:
            return

        organism.genome.mobility += random.uniform(
            -0.2,
            0.2
        )

        organism.genome.absorption_rate += random.uniform(
            -0.2,
            0.2
        )

        organism.genome.sensory_radius += random.uniform(
            -0.5,
            0.5
        )

        organism.genome.metabolic_efficiency += random.uniform(
            -0.1,
            0.1
        )

        organism.genome.gradient_response += random.uniform(
            -0.5,
            0.5
        )

        self.clamp_genome(organism)

    def clamp_genome(
        self,
        organism: Organism
    ) -> None:

        g = organism.genome

        g.mobility = max(0.1, g.mobility)

        g.absorption_rate = max(
            0.01,
            g.absorption_rate
        )

        g.sensory_radius = max(
            1.0,
            g.sensory_radius
        )

        g.metabolic_efficiency = max(
            0.1,
            g.metabolic_efficiency
        )

        g.gradient_response = max(
            0.1,
            g.gradient_response
        )