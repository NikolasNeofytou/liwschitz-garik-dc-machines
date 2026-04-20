"""
Chapter 2 · Core module — the physics of brush-to-segment commutation.

Three TODOs.  Work in order.
"""

from __future__ import annotations

import numpy as np

from .types import CoilUnderCommutation


# ---------------------------------------------------------------------------
# TODO 1 — Straight-line (linear/ideal) commutation.
#
# Read: Chapter 2, "Linear commutation" / "Ideal commutation".
# Unlocks: tests/test_basic.py::TestLinearCommutation
#
# WHAT to implement:
#     For a coil with initial current +I0, if commutation is linear over
#     time Tc, the coil current as a function of time in [0, Tc] is
#         i(t) = I0 * (1 - 2*t/Tc)
#     Before 0 it is +I0; after Tc it is -I0.
#
#     Return the current at each sample of `t_s`.
# ---------------------------------------------------------------------------
def linear_commutation_current(
    coil: CoilUnderCommutation,
    t_s: np.ndarray,
) -> np.ndarray:
    """Straight-line coil-current profile during commutation."""
    raise NotImplementedError("TODO 1: linear commutation current")


# ---------------------------------------------------------------------------
# TODO 2 — Resistance commutation (a purely resistive circuit model).
#
# Read: Chapter 2, "Resistance commutation".
# Unlocks: tests/test_edges.py::TestResistanceCommutation
#
# WHAT to implement:
#     In resistance commutation the brush contact is modelled as a pair
#     of resistances whose contact areas change linearly with time.  If
#     coil inductance is neglected entirely, the current divides between
#     the two brush-segment resistances in inverse proportion to them,
#     and you can show that i(t) comes out to the SAME straight-line form
#     as TODO 1 — this is not a coincidence, it is why the textbook calls
#     the ideal profile "linear".  Implement it explicitly from the
#     resistance ratio so you see why.
#
# HINT:
#     The leading segment has contact fraction (1 - t/Tc); the trailing
#     segment has contact fraction t/Tc.  Current division gives
#         i(t) = I0 * [ (1 - t/Tc) - (t/Tc) ] = I0 * (1 - 2*t/Tc).
# ---------------------------------------------------------------------------
def resistance_commutation_current(
    coil: CoilUnderCommutation,
    t_s: np.ndarray,
) -> np.ndarray:
    """Coil current assuming resistance-only model of the brush contact."""
    raise NotImplementedError("TODO 2: resistance commutation current")


# ---------------------------------------------------------------------------
# TODO 3 — The reactance (inductive) voltage that causes sparking.
#
# Read: Chapter 2, "Reactance voltage" / "Sparking".
# Unlocks: tests/test_hard.py
#
# WHAT to implement:
#     For a linear commutation profile the reactance voltage at the
#     brush is
#         e_r = L * di/dt = -2 * L * I0 / Tc
#     (note the sign — di/dt is negative).  Return its magnitude.
#
#     This is the voltage the interpole (commutating pole) has to cancel.
# ---------------------------------------------------------------------------
def reactance_voltage(coil: CoilUnderCommutation) -> float:
    """The magnitude of the reactance voltage during linear commutation."""
    raise NotImplementedError("TODO 3: reactance voltage |2 L I0 / Tc|")
