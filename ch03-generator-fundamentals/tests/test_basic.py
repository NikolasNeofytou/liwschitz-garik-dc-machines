"""TODO 1 — armature ampere-turns per pole."""

import pytest

from src.core import armature_ampere_turns_per_pole
from src.types import ArmatureLoading


class TestArmatureAmpereTurns:
    def test_canonical_numbers(self) -> None:
        # Z=400, Ia=40 A, A=4 (lap), P=4
        # AT_a/pole = 400 * 40 / (2*4*4) = 500 At/pole
        load = ArmatureLoading(armature_current_A=40.0, armature_conductors=400,
                                parallel_paths=4, poles=4)
        assert armature_ampere_turns_per_pole(load) == pytest.approx(500.0)

    def test_zero_current_gives_zero_AT(self) -> None:
        load = ArmatureLoading(armature_current_A=0.0, armature_conductors=400,
                                parallel_paths=4, poles=4)
        assert armature_ampere_turns_per_pole(load) == 0.0

    def test_doubling_current_doubles_AT(self) -> None:
        a = ArmatureLoading(armature_current_A=10.0, armature_conductors=400,
                             parallel_paths=4, poles=4)
        b = ArmatureLoading(armature_current_A=20.0, armature_conductors=400,
                             parallel_paths=4, poles=4)
        assert armature_ampere_turns_per_pole(b) == pytest.approx(
            2.0 * armature_ampere_turns_per_pole(a)
        )
