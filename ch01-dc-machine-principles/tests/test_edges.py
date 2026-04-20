"""
test_edges.py — TODO 3.

The commutator as a function.  Edge cases live here — empty inputs, inputs
that are already non-negative, inputs that span the zero crossing.
"""

from __future__ import annotations

import numpy as np
import pytest

from src.core import commutate


class TestCommutator:
    def test_empty_input_returns_empty(self) -> None:
        out = commutate(np.array([]))
        assert out.shape == (0,)

    def test_all_positive_passes_through(self) -> None:
        emf = np.array([0.1, 0.5, 1.0, 0.5, 0.1])
        result = commutate(emf)
        np.testing.assert_allclose(result, emf)

    def test_all_negative_is_flipped_positive(self) -> None:
        emf = np.array([-0.1, -0.5, -1.0, -0.5, -0.1])
        result = commutate(emf)
        np.testing.assert_allclose(result, np.abs(emf))

    def test_full_sine_wave_becomes_rectified(self) -> None:
        theta = np.linspace(0, 2 * np.pi, 1000)
        emf = np.sin(theta)
        brush = commutate(emf)
        # Every sample must be non-negative.
        assert np.all(brush >= 0.0)
        # Mean of |sin(theta)| over one period is 2/pi.
        assert brush.mean() == pytest.approx(2.0 / np.pi, rel=1e-2)

    def test_does_not_mutate_input(self) -> None:
        original = np.array([-1.0, -0.5, 0.0, 0.5, 1.0])
        snapshot = original.copy()
        _ = commutate(original)
        np.testing.assert_array_equal(original, snapshot)
