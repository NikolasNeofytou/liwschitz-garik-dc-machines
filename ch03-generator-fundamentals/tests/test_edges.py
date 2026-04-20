"""TODO 2 — cross-magnetising vs demagnetising."""

import pytest

from src.core import armature_ampere_turns_per_pole, armature_reaction_components
from src.types import ArmatureLoading


class TestArmatureReactionComponents:
    def test_no_brush_shift_is_pure_cross(self) -> None:
        load = ArmatureLoading(armature_current_A=40.0, armature_conductors=400,
                                parallel_paths=4, poles=4, brush_shift_deg=0.0)
        cross, demag = armature_reaction_components(load)
        total = armature_ampere_turns_per_pole(load)
        assert cross == pytest.approx(total)
        assert demag == pytest.approx(0.0, abs=1e-9)

    def test_components_sum_to_total(self) -> None:
        load = ArmatureLoading(armature_current_A=40.0, armature_conductors=400,
                                parallel_paths=4, poles=4, brush_shift_deg=10.0)
        cross, demag = armature_reaction_components(load)
        total = armature_ampere_turns_per_pole(load)
        assert cross + demag == pytest.approx(total)

    def test_larger_shift_gives_more_demagnetisation(self) -> None:
        small = ArmatureLoading(armature_current_A=40.0, armature_conductors=400,
                                 parallel_paths=4, poles=4, brush_shift_deg=5.0)
        big = ArmatureLoading(armature_current_A=40.0, armature_conductors=400,
                               parallel_paths=4, poles=4, brush_shift_deg=20.0)
        _, d_small = armature_reaction_components(small)
        _, d_big = armature_reaction_components(big)
        assert d_big > d_small
