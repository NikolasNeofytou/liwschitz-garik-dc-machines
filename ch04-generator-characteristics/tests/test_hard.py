"""TODO 3 — shunt-generator voltage build-up."""

import math
import pytest

from src.core import shunt_no_load_voltage
from src.types import ShuntGenerator


def _occ(If: float) -> float:
    return 240.0 * math.tanh(If / 2.0)


class TestShuntBuildUp:
    def test_builds_up_below_critical(self) -> None:
        gen = ShuntGenerator(
            armature_resistance_ohm=0.4, field_resistance_ohm=40.0, occ=_occ,
        )
        V = shunt_no_load_voltage(gen)
        assert V > 200.0          # builds up to somewhere near saturation
        assert V < 245.0

    def test_stays_dead_above_critical(self) -> None:
        # Slope at origin = 120, so R_f = 200 is well above critical.
        gen = ShuntGenerator(
            armature_resistance_ohm=0.4, field_resistance_ohm=200.0, occ=_occ,
        )
        V = shunt_no_load_voltage(gen)
        assert V < 20.0           # collapses to roughly the residual

    def test_terminates(self) -> None:
        gen = ShuntGenerator(
            armature_resistance_ohm=0.4, field_resistance_ohm=200.0, occ=_occ,
        )
        # If the iteration were infinite the test would hang; asserting
        # that it returns at all is the point.
        V = shunt_no_load_voltage(gen, max_iter=50)
        assert math.isfinite(V)
