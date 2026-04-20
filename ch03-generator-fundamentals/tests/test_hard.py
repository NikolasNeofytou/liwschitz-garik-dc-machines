"""TODO 3 — neutral axis shift under load."""

import pytest

from src.core import neutral_axis_shift_deg
from src.types import ArmatureLoading


class TestNeutralAxisShift:
    def test_no_load_no_shift(self) -> None:
        load = ArmatureLoading(armature_current_A=0.0, armature_conductors=400,
                                parallel_paths=4, poles=4)
        assert neutral_axis_shift_deg(load, AT_f_per_pole=1000.0) == pytest.approx(0.0)

    def test_heavier_load_gives_bigger_shift(self) -> None:
        light = ArmatureLoading(armature_current_A=10.0, armature_conductors=400,
                                 parallel_paths=4, poles=4)
        heavy = ArmatureLoading(armature_current_A=40.0, armature_conductors=400,
                                 parallel_paths=4, poles=4)
        s_light = neutral_axis_shift_deg(light, AT_f_per_pole=1000.0)
        s_heavy = neutral_axis_shift_deg(heavy, AT_f_per_pole=1000.0)
        assert s_heavy > s_light

    def test_stronger_field_gives_smaller_shift(self) -> None:
        load = ArmatureLoading(armature_current_A=40.0, armature_conductors=400,
                                parallel_paths=4, poles=4)
        s_weak = neutral_axis_shift_deg(load, AT_f_per_pole=500.0)
        s_strong = neutral_axis_shift_deg(load, AT_f_per_pole=2000.0)
        assert s_strong < s_weak
