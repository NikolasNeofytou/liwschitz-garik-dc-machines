"""
test_properties.py — TODO 5.

Deeper property of the multi-coil armature: ripple is a monotonically
non-increasing function of coil count, and it collapses toward zero.
"""

from __future__ import annotations

import pytest

from src.core import fractional_ripple


class TestFractionalRipple:
    def test_single_coil_is_full_ripple(self) -> None:
        assert fractional_ripple(1) == pytest.approx(1.0, abs=1e-6)

    def test_ripple_is_non_negative(self) -> None:
        for n in [1, 2, 4, 8, 16, 32, 64]:
            assert 0.0 <= fractional_ripple(n) <= 1.0 + 1e-9

    def test_ripple_monotonically_decreases(self) -> None:
        values = [fractional_ripple(n) for n in [1, 2, 4, 8, 16, 32, 64]]
        for a, b in zip(values, values[1:]):
            assert b <= a + 1e-6, f"ripple increased: {values}"

    def test_ripple_tends_to_zero(self) -> None:
        assert fractional_ripple(128) < 0.05
        assert fractional_ripple(256) < 0.02
