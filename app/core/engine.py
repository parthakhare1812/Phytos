# engine.py

from __future__ import annotations

import pygame
from typing import Tuple

from app.config import (
    WINDOW_SIZE,
    FPS
)

from app.core.simulation import Simulation
from app.visualization.renderer import Renderer


class Engine:

    def __init__(self) -> None:

        pygame.init()

        self.screen = pygame.display.set_mode(
            (WINDOW_SIZE, WINDOW_SIZE)
        )

        pygame.display.set_caption(
            "Phytos Differential Ecosystem"
        )

        self.clock = pygame.time.Clock()

        self.simulation = Simulation()

        self.renderer = Renderer(self.screen)

        self.running = True

    def handle_events(self) -> None:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

    def update(self) -> None:

        self.simulation.update()

    def render(self) -> None:

        self.renderer.render(
            self.simulation
        )

    def run(self) -> None:

        while self.running:

            self.clock.tick(FPS)

            self.handle_events()

            self.update()

            self.render()

        pygame.quit()