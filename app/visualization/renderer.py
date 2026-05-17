# renderer.py

from __future__ import annotations

import pygame
import numpy as np

from app.config import (
    WINDOW_SIZE,
    GRID_SIZE
)

from app.visualization.colors import (
    BACKGROUND,
    ORGANISM
)

from app.core.utils import (
    normalize_field
)


class Renderer:

    """
    High-performance renderer for
    fluid ecosystem visualization.
    """

    def __init__(
        self,
        screen: pygame.Surface
    ):

        self.screen = screen

    def render(
        self,
        simulation
    ) -> None:

        self.screen.fill(BACKGROUND)

        self.render_field(
            simulation.fluid.field
        )

        self.render_organisms(
            simulation.organisms
        )

        pygame.display.flip()

    def render_field(
        self,
        field: np.ndarray
    ) -> None:

        normalized = normalize_field(field)

        rgb = np.zeros(
            (
                GRID_SIZE,
                GRID_SIZE,
                3
            ),
            dtype=np.uint8
        )

        rgb[..., 0] = normalized * 20
        rgb[..., 1] = normalized * 180
        rgb[..., 2] = normalized * 255

        surface = pygame.surfarray.make_surface(
            rgb
        )

        surface = pygame.transform.scale(
            surface,
            (
                WINDOW_SIZE,
                WINDOW_SIZE
            )
        )

        self.screen.blit(surface, (0, 0))

    def render_organisms(
        self,
        organisms
    ) -> None:

        scale = (
            WINDOW_SIZE / GRID_SIZE
        )

        for organism in organisms:

            x = int(organism.x * scale)
            y = int(organism.y * scale)

            pygame.draw.circle(
                self.screen,
                ORGANISM,
                (x, y),
                organism.radius
            )