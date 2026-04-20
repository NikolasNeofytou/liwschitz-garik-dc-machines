"""TODO 1 — separately-excited terminal voltage."""

import math
import pytest

from src.core import separately_excited_terminal_voltage
from src.types import SeparatelyExcitedGenerator


def _occ(If: float) -> float:
    """A saturating OCC that returns 240 V at field current 5 A."""
    return 240.0 * math.tanh(If / 2.0)


class TestSeparatelyExcitedTerminalVoltage:
    def test_no_load_equals_E(self) -> None:
        gen = SeparatelyExcitedGenerator(
            armature_resistance_ohm=0.4, field_current_A=5.0, occ=_occ,
        )
        assert separately_excited_terminal_voltage(gen, 0.0) == pytest.approx(_occ(5.0))

    def test_terminal_drops_with_load(self) -> None:
        gen = SeparatelyExcitedGenerator(
            armature_resistance_ohm=0.4, field_current_A=5.0, occ=_occ,
        )
        V_noload = separately_excited_terminal_voltage(gen, 0.0)
        V_load = separately_excited_terminal_voltage(gen, 50.0)
        assert V_load == pytest.approx(V_noload - 50.0 * 0.4)

    def test_zero_Ra_gives_constant_V(self) -> None:
        gen = SeparatelyExcitedGenerator(
            armature_resistance_ohm=0.0, field_current_A=5.0, occ=_occ,
        )
        assert separately_excited_terminal_voltage(gen, 100.0) == pytest.approx(_occ(5.0))
