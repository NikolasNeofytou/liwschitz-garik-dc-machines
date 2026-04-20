"""TODO 1 — linear commutation current."""

import numpy as np
import pytest

from src.core import linear_commutation_current
from src.types import CoilUnderCommutation


def make_coil(**kw):
    d = dict(inductance_H=0.5e-3, resistance_ohm=0.01,
             initial_current_A=10.0, commutation_period_s=1e-3)
    d.update(kw)
    return CoilUnderCommutation(**d)


class TestLinearCommutation:
    def test_starts_at_I0(self) -> None:
        coil = make_coil()
        i = linear_commutation_current(coil, np.array([0.0]))
        assert i[0] == pytest.approx(10.0)

    def test_ends_at_minus_I0(self) -> None:
        coil = make_coil()
        i = linear_commutation_current(coil, np.array([coil.commutation_period_s]))
        assert i[0] == pytest.approx(-10.0)

    def test_midpoint_is_zero(self) -> None:
        coil = make_coil()
        i = linear_commutation_current(coil, np.array([coil.commutation_period_s / 2]))
        assert abs(i[0]) < 1e-9

    def test_is_linear(self) -> None:
        coil = make_coil()
        t = np.linspace(0, coil.commutation_period_s, 100)
        i = linear_commutation_current(coil, t)
        # slope = -2 * I0 / Tc
        np.testing.assert_allclose(np.diff(i) / np.diff(t),
                                    -2 * coil.initial_current_A / coil.commutation_period_s,
                                    rtol=1e-6)
