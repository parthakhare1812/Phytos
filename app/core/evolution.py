# evolution.py

from __future__ import annotations

import random
from typing import List

from app.core.organism import Organism


class EvolutionManager:

    def __init__(
        self,
        mutation_rate: float = 0.05,
        reproduction_threshold: float = 30.0
    ) -> None:

        self.mutation_rate = mutation_rate
        self.reproduction_threshold = reproduction_threshold

    def evolve(
        self,
        population: List[Organism]
    ) -> List[Organism]:

        offspring = []

        for organism in population:

            if organism.energy >= self.reproduction_threshold:

                child = organism.clone()

                child.genome.mutate(
                    self.mutation_rate
                )

                child.energy = organism.energy * 0.5

                organism.energy *= 0.5

                offspring.append(child)

        population.extend(offspring)

        return population