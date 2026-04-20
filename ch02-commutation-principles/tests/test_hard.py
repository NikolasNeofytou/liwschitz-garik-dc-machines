"""TODO 3 — reactance voltage, the cause of sparking."""

import pytest

from src.core import reactance_voltage
from src.types import CoilUnderCommutation


class TestReactanceVoltage:
    def test_matches_2_L_I0_over_Tc(self) -> None:
        coil = CoilUnderCommutation(
            inductance_H=0.5e-3, resistance_ohm=0.01,
            initial_current_A=10.0, commutation_period_s=1e-3,
        )
        # |2 * L * I0 / Tc| = 2 * 0.5e-3 * 10 / 1e-3 = 10 V
        assert reactance_voltage(coil) == pytest.approx(10.0)

    def test_scales_linearly_with_inductance(self) -> None:
        a = CoilUnderCommutation(inductance_H=0.25e-3, resistance_ohm=0.01,
                                  initial_current_A=10.0, commutation_period_s=1e-3)
        b = CoilUnderCommutation(inductance_H=0.50e-3, resistance_ohm=0.01,
                                  initial_current_A=10.0, commutation_period_s=1e-3)
        assert reactance_voltage(b) == pytest.approx(2.0 * reactance_voltage(a))

    def test_scales_linearly_with_current(self) -> None:
        a = CoilUnderCommutation(inductance_H=0.5e-3, resistance_ohm=0.01,
                                  initial_current_A=5.0, commutation_period_s=1e-3)
        b = CoilUnderCommutation(inductance_H=0.5e-3, resistance_ohm=0.01,
                                  initial_current_A=20.0, commutation_period_s=1e-3)
        assert reactance_voltage(b) == pytest.approx(4.0 * reactance_voltage(a))

    def test_shorter_period_means_higher_voltage(self) -> None:
        slow = CoilUnderCommutation(inductance_H=0.5e-3, resistance_ohm=0.01,
                                     initial_current_A=10.0, commutation_period_s=2e-3)
        fast = CoilUnderCommutation(inductance_H=0.5e-3, resistance_ohm=0.01,
                                     initial_current_A=10.0, commutation_period_s=0.5e-3)
        assert reactance_voltage(fast) > reactance_voltage(slow)
