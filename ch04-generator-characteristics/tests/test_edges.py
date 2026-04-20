"""TODO 2 — critical field resistance."""

import math
import pytest

from src.core import critical_field_resistance
from src.types import ShuntGenerator


class TestCriticalFieldResistance:
    def test_tanh_occ_critical_slope(self) -> None:
        # OCC: E = 240 * tanh(If / 2).  Slope at origin = 240/2 = 120.
        gen = ShuntGenerator(
            armature_resistance_ohm=0.4, field_resistance_ohm=40.0,
            occ=lambda If: 240.0 * math.tanh(If / 2.0),
        )
        assert critical_field_resistance(gen) == pytest.approx(120.0, rel=5e-3)

    def test_linear_occ_critical_is_the_slope(self) -> None:
        # OCC: E = 50 * If.  Slope at origin = 50.
        gen = ShuntGenerator(
            armature_resistance_ohm=0.4, field_resistance_ohm=20.0,
            occ=lambda If: 50.0 * If,
        )
        assert critical_field_resistance(gen) == pytest.approx(50.0, rel=1e-3)
