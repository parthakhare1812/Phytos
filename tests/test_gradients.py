# test_gradients.py

from __future__ import annotations

import numpy as np

from app.core.gradients import (
    compute_gradient,
    gradient_magnitude
)


def test_gradient_shapes():

    field = np.random.rand(32, 32)

    gx, gy = compute_gradient(field)

    assert gx.shape == field.shape
    assert gy.shape == field.shape


def test_gradient_magnitude():

    field = np.random.rand(32, 32)

    gx, gy = compute_gradient(field)

    magnitude = gradient_magnitude(
        gx,
        gy
    )

    assert magnitude.shape == field.shape


def test_gradient_non_negative():

    field = np.random.rand(32, 32)

    gx, gy = compute_gradient(field)

    magnitude = gradient_magnitude(
        gx,
        gy
    )

    assert np.all(magnitude >= 0)