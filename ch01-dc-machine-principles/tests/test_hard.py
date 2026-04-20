"""
test_hard.py — TODO 4.

This is the Phase 1 scenario done right: the multi-coil armature.  When
you ran `feel_the_problem.py` the ripple was 100% because there was one
coil.  Here we verify that adding coils makes the ripple collapse.
"""

from __future__ import annotations

import numpy as np
import pytest

from src.core import multi_coil_brush_voltage


class TestMultiCoilBrushVoltage:
    def test_single_coil_matches_rectified_sine(self) -> None:
        """With coil_count=1 the brush voltage is just |peak * sin(theta)|."""
        theta = np.linspace(0, 2 * np.pi, 500)
        brush = multi_coil_brush_voltage(theta, peak_emf=1.0, coil_count=1)
        expected = np.abs(np.sin(theta))
        np.testing.assert_allclose(brush, expected, atol=1e-9)

    def test_output_is_non_negative(self) -> None:
        theta = np.linspace(0, 2 * np.pi, 500)
        for n in [1, 2, 4, 8, 16]:
            brush = multi_coil_brush_voltage(theta, peak_emf=1.0, coil_count=n)
            assert np.all(brush >= 0.0), f"negative values for coil_count={n}"

    def test_peak_never_exceeds_peak_emf(self) -> None:
        theta = np.linspace(0, 2 * np.pi, 500)
        for n in [1, 2, 4, 8, 16]:
            brush = multi_coil_brush_voltage(theta, peak_emf=1.0, coil_count=n)
            assert brush.max() <= 1.0 + 1e-9

    def test_more_coils_means_higher_minimum(self) -> None:
        """The trough of the brush voltage rises monotonically as coils are added."""
        theta = np.linspace(0, 2 * np.pi, 2000)
        troughs = [
            multi_coil_brush_voltage(theta, peak_emf=1.0, coil_count=n).min()
            for n in [1, 2, 4, 8, 16, 32]
        ]
        for prev, curr in zip(troughs, troughs[1:]):
            assert curr >= prev - 1e-9, f"trough went down: {troughs}"

    def test_two_coils_have_known_minimum(self) -> None:
        """For two coils 90 degrees apart, brush voltage = peak * max(|sin t|, |cos t|).
        Its minimum over one period occurs at t = pi/4 and equals peak / sqrt(2)."""
        theta = np.linspace(0, 2 * np.pi, 5000)
        brush = multi_coil_brush_voltage(theta, peak_emf=1.0, coil_count=2)
        assert brush.min() == pytest.approx(1.0 / np.sqrt(2), rel=1e-2)
