"""
Chapter 1 · Core module.

You will implement five functions in order.  Each is guarded with
`raise NotImplementedError(...)` so the whole test suite runs today and
turns green one TODO at a time.

Run `pytest` from this chapter's directory.  `tests/test_basic.py` maps
to TODO 1 and 2, `tests/test_edges.py` to TODO 3, `tests/test_hard.py`
to TODO 4 (the Phase 1 scenario done right), and `tests/test_properties.py`
to TODO 5.

Do NOT modify the test files.  Do NOT import hidden answer keys.  The
textbook is the solution manual; this module is for you to fill in.
"""

from __future__ import annotations

import math
from typing import Sequence

import numpy as np

from .types import MachineGeometry


# ---------------------------------------------------------------------------
# TODO 1 — Induced EMF in a single conductor.
#
# Read: Chapter 1, "Induced EMF in a single conductor".
# Unlocks: tests/test_basic.py::TestConductorEMF
#
# WHAT to implement:
#     The instantaneous EMF induced in a single straight conductor of length
#     `length_m`, moving at velocity `velocity_m_s` perpendicular to a uniform
#     field `flux_density_T`.  When the motion is not perpendicular — i.e.
#     the angle between the conductor's velocity and the field lines is
#     `angle_rad` — only the perpendicular component of velocity contributes.
#
# HINT (not a solution):
#     This is the form e = B * l * v that the book derives from Faraday's
#     law.  You need exactly one trig function to account for the angle.
# ---------------------------------------------------------------------------
def conductor_emf(
    flux_density_T: float,
    length_m: float,
    velocity_m_s: float,
    angle_rad: float,
) -> float:
    """EMF induced in a single conductor — see TODO 1 above."""
    raise NotImplementedError("TODO 1: induced EMF in a single conductor")


# ---------------------------------------------------------------------------
# TODO 2 — The EMF equation of a DC machine.
#
# Read: Chapter 1, derivation of  E = (P * Phi * N * Z) / (60 * A).
# Unlocks: tests/test_basic.py::TestArmatureEMF
#
# WHAT to implement:
#     The steady-state average EMF of a DC machine as a function of the
#     machine's `MachineGeometry` and its rotational speed in rpm.
#
# HINT:
#     This is a single line of arithmetic once you have the parts named
#     correctly.  The helper `dcmachines.circuits.induced_emf_dc` does
#     exactly this job — for this TODO, DON'T use it; write the formula
#     yourself so you feel where each factor comes from.  Later chapters
#     are free to import the helper.
# ---------------------------------------------------------------------------
def armature_emf_dc(geom: MachineGeometry, speed_rpm: float) -> float:
    """Average EMF at the brushes — see TODO 2 above."""
    raise NotImplementedError("TODO 2: E = P * Phi * N * Z / (60 * A)")


# ---------------------------------------------------------------------------
# TODO 3 — The commutator, as a function.
#
# Read: Chapter 1, section on the split-ring commutator.
# Unlocks: tests/test_edges.py
#
# WHAT to implement:
#     Given the raw alternating EMF waveform of a single rotating loop,
#     return the waveform that the external brushes see.  In the ideal
#     limit (zero brush overlap, zero segment resistance) every negative
#     half-cycle is inverted.  The brushes never see negative voltage.
#
# HINT:
#     The ideal commutator is an arithmetic operation numpy already
#     provides.  Look up how to operate element-wise on a 1-D array.
#
# EDGE CASES to think about:
#     - What if `alternating_emf` is length 0?  (Return an empty array
#       of the same shape.)
#     - Does your implementation mutate the input array?  (It must NOT.)
# ---------------------------------------------------------------------------
def commutate(alternating_emf: np.ndarray) -> np.ndarray:
    """Ideal split-ring commutator — see TODO 3 above."""
    raise NotImplementedError("TODO 3: rectify the loop EMF")


# ---------------------------------------------------------------------------
# TODO 4 — Multi-coil armature: ripple collapses as coils are added.
#
# Read: Chapter 1, multi-coil armature figure + surrounding discussion.
# Unlocks: tests/test_hard.py   (this is the Phase 1 scenario, done right)
#
# WHAT to implement:
#     Simulate the brush voltage of a machine whose armature has
#     `coil_count` uniformly-spaced coils, all rotating in the same steady
#     field.  Each coil produces a sinusoidal EMF phase-shifted by
#     (2*pi / coil_count) from the previous one.  Because of the commutator
#     and brush arrangement, at any instant the brushes tap the coil whose
#     EMF is currently the largest in magnitude; the brush voltage is
#     therefore  max over coils of |single-loop EMF of that coil| .
#
# INPUTS:
#     theta_rad     (ndarray) angular positions of coil #1 at each sample
#     peak_emf      (float)   peak EMF of a single coil (B*l*v at theta=pi/2)
#     coil_count    (int)     how many coils are on the armature
#
# OUTPUT:
#     ndarray the same shape as theta_rad, giving the brush voltage at
#     each sample.
#
# HINT:
#     Build a (coil_count, len(theta)) array of phase-shifted sinusoids,
#     take the absolute value, then reduce across axis 0 with np.max.
#     As coil_count grows the ripple should visibly shrink toward zero.
# ---------------------------------------------------------------------------
def multi_coil_brush_voltage(
    theta_rad: np.ndarray,
    peak_emf: float,
    coil_count: int,
) -> np.ndarray:
    """Brush voltage of a multi-coil armature — see TODO 4 above."""
    raise NotImplementedError("TODO 4: multi-coil brush voltage")


# ---------------------------------------------------------------------------
# TODO 5 — Ripple as a function of coil count.
#
# Read: Chapter 1, the ripple discussion and the figure showing ripple
#       vs. number of coils.
# Unlocks: tests/test_properties.py
#
# WHAT to implement:
#     For a given coil count, return the fractional peak-to-peak ripple of
#     the brush voltage:
#
#         ripple = (V_peak - V_trough) / V_peak
#
#     Over one full electrical period.  Your implementation must be a
#     pure function of `coil_count` (assume an ideal machine).
#
# HINT:
#     Sample theta over [0, 2*pi) densely, call `multi_coil_brush_voltage`,
#     compute peak and trough, plug them into the formula.
#
# PROPERTY the test suite will check:
#     ripple is monotonically NON-INCREASING in coil_count.
#     For 1 coil, ripple = 1.0 (i.e. 100%).
#     For a very large coil_count, ripple -> 0.
# ---------------------------------------------------------------------------
def fractional_ripple(coil_count: int) -> float:
    """Peak-to-peak ripple as a fraction of peak — see TODO 5 above."""
    raise NotImplementedError("TODO 5: ripple as a function of coil count")
