"""TODO 2 — resistance commutation."""

import numpy as np
import pytest

from src.core import linear_commutation_current, resistance_commutation_current
from src.types import CoilUnderCommutation


class TestResistanceCommutation:
    """The punchline of the chapter: pure-resistance commutation produces
    exactly the straight-line profile of TODO 1."""

    def test_matches_linear_profile(self) -> None:
        coil = CoilUnderCommutation(
            inductance_H=0.5e-3, resistance_ohm=0.01,
            initial_current_A=10.0, commutation_period_s=1e-3,
        )
        t = np.linspace(0, coil.commutation_period_s, 200)
        i_lin = linear_commutation_current(coil, t)
        i_res = resistance_commutation_current(coil, t)
        np.testing.assert_allclose(i_res, i_lin, atol=1e-9)
