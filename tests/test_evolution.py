# test_evolution.py

from __future__ import annotations

from app.core.organism import Organism
from app.core.evolution import EvolutionManager


def test_reproduction():

    organism = Organism()

    organism.energy = 100.0

    evolution = EvolutionManager()

    population = [organism]

    evolved = evolution.evolve(population)

    assert len(evolved) > 1


def test_child_has_genome():

    organism = Organism()

    organism.energy = 100.0

    evolution = EvolutionManager()

    population = [organism]

    evolved = evolution.evolve(population)

    child = evolved[-1]

    assert child.genome is not None