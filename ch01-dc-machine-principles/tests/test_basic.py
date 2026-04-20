"""
test_basic.py — TODO 1 and TODO 2.

Basic sanity of the EMF formulae before anything dynamic happens.
"""

from __future__ import annotations

import math

import pytest

from src.core import armature_emf_dc, conductor_emf
from src.types import MachineGeometry


class TestConductorEMF:
    """TODO 1 — induced EMF in a single conductor."""

    def test_perpendicular_motion_gives_Blv(self) -> None:
        # B=1 T, l=1 m, v=1 m/s, perpendicular => e = 1 V
        assert conductor_emf(1.0, 1.0, 1.0, math.pi / 2) == pytest.approx(1.0, rel=1e-9)

    def test_parallel_motion_gives_zero(self) -> None:
        # A conductor moving along the field lines induces no EMF.
        assert conductor_emf(1.0, 1.0, 1.0, 0.0) == pytest.approx(0.0, abs=1e-12)

    def test_scales_linearly_with_field(self) -> None:
        e_low = conductor_emf(0.5, 1.0, 1.0, math.pi / 2)
        e_high = conductor_emf(2.0, 1.0, 1.0, math.pi / 2)
        assert e_high == pytest.approx(4.0 * e_low)

    def test_scales_linearly_with_length(self) -> None:
        e_short = conductor_emf(1.0, 0.1, 5.0, math.pi / 2)
        e_long = conductor_emf(1.0, 0.4, 5.0, math.pi / 2)
        assert e_long == pytest.approx(4.0 * e_short)

    def test_scales_linearly_with_velocity(self) -> None:
        e_slow = conductor_emf(1.0, 1.0, 1.0, math.pi / 2)
        e_fast = conductor_emf(1.0, 1.0, 10.0, math.pi / 2)
        assert e_fast == pytest.approx(10.0 * e_slow)


class TestArmatureEMF:
    """TODO 2 — E = P * Phi * N * Z / (60 * A)."""

    def make_geometry(self, **overrides) -> MachineGeometry:
        defaults = dict(
            poles=4,
            flux_per_pole_Wb=0.02,
            armature_conductors=400,
            parallel_paths=4,        # lap-wound: A = P
            coil_count=50,
            conductor_length_m=0.2,
            armature_radius_m=0.1,
        )
        defaults.update(overrides)
        return MachineGeometry(**defaults)

    def test_rated_speed_gives_expected_emf(self) -> None:
        # E = 4 * 0.02 * 1500 * 400 / (60 * 4) = 200 V
        geom = self.make_geometry()
        assert armature_emf_dc(geom, 1500.0) == pytest.approx(200.0, rel=1e-9)

    def test_emf_is_zero_at_rest(self) -> None:
        geom = self.make_geometry()
        assert armature_emf_dc(geom, 0.0) == pytest.approx(0.0, abs=1e-12)

    def test_emf_scales_linearly_with_speed(self) -> None:
        geom = self.make_geometry()
        e1 = armature_emf_dc(geom, 1000.0)
        e2 = armature_emf_dc(geom, 2000.0)
        assert e2 == pytest.approx(2.0 * e1)

    def test_emf_scales_linearly_with_flux(self) -> None:
        g_low = self.make_geometry(flux_per_pole_Wb=0.01)
        g_high = self.make_geometry(flux_per_pole_Wb=0.03)
        assert armature_emf_dc(g_high, 1500.0) == pytest.approx(
            3.0 * armature_emf_dc(g_low, 1500.0)
        )

    def test_wave_winding_gives_double_emf_of_lap(self) -> None:
        """Wave (A=2) has half the parallel paths of lap (A=P=4),
        so for the same Z it produces TWICE the EMF."""
        lap = self.make_geometry(parallel_paths=4)
        wave = self.make_geometry(parallel_paths=2)
        assert armature_emf_dc(wave, 1500.0) == pytest.approx(
            2.0 * armature_emf_dc(lap, 1500.0)
        )
