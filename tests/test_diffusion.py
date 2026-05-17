# test_diffusion.py

from __future__ import annotations

import numpy as np

from app.core.diffusion import diffuse


def test_diffusion_shape():

    field = np.random.rand(64, 64).astype(np.float32)

    result = diffuse(
        field,
        diffusion_rate=0.18,
        dt=1.0
    )

    assert result.shape == field.shape


def test_diffusion_non_negative():

    field = np.random.rand(64, 64).astype(np.float32)

    result = diffuse(
        field,
        diffusion_rate=0.18,
        dt=1.0
    )

    assert np.all(result >= 0)


def test_diffusion_changes_field():

    field = np.zeros((64, 64), dtype=np.float32)

    field[32, 32] = 100.0

    result = diffuse(
        field,
        diffusion_rate=0.18,
        dt=1.0
    )

    assert result[32, 32] < 100.0