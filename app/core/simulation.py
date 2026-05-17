# simulation.py

from __future__ import annotations

import numpy as np

from app.config import (
    GRID_SIZE,
    INITIAL_ORGANISMS
)

from app.core.fluid_solver import FluidSolver
from app.core.organism import Organism
from app.core.evolution import EvolutionManager


class Simulation:

    def __init__(self):

        self.fluid = FluidSolver(
            width=GRID_SIZE,
            height=GRID_SIZE
        )

        self.organisms = [
            Organism()
            for _ in range(
                INITIAL_ORGANISMS
            )
        ]

        self.evolution = EvolutionManager()

        self.step_count = 0

    def inject_random_sources(self):

        for _ in range(5):

            x = np.random.randint(0, GRID_SIZE)
            y = np.random.randint(0, GRID_SIZE)

            self.fluid.add_source(
                x,
                y,
                radius=5,
                strength=25
            )

    def update(self):

        self.inject_random_sources()

        self.fluid.step()

        field = self.fluid.get_field()

        for organism in self.organisms:

            organism.update(field)

        self.organisms = [
            organism
            for organism in self.organisms
            if organism.alive
        ]

        self.organisms = self.evolution.evolve(
            self.organisms
        )

        self.step_count += 1