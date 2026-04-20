"""
Chapter 3 · Core module — generator fundamentals & armature reaction.

Three TODOs.
"""

from __future__ import annotations

import math

from .types import ArmatureLoading


# ---------------------------------------------------------------------------
# TODO 1 — Total armature ampere-turns per pole.
#
# Read: Chapter 3, "Armature ampere-turns per pole".
# Unlocks: tests/test_basic.py::TestArmatureAmpereTurns
#
# WHAT to implement:
#     AT_a/pole = (Z * Ia) / (2 * A * P)
#     where the factor of 2 accounts for one conductor under a pole
#     carrying Ia/A — so the conductors under one pole contribute half
#     the armature's total ampere-conductors.
#
# The textbook may present it as I * Z / (2 * A * P) — same thing.
# ---------------------------------------------------------------------------
def armature_ampere_turns_per_pole(load: ArmatureLoading) -> float:
    """AT_a per pole."""
    raise NotImplementedError("TODO 1: Z * Ia / (2 * A * P)")


# ---------------------------------------------------------------------------
# TODO 2 — Decomposition of armature reaction into cross-magnetising and
#          demagnetising components when brushes are shifted.
#
# Read: Chapter 3, "Cross-magnetising and demagnetising ampere-turns".
# Unlocks: tests/test_edges.py
#
# WHAT to implement:
#     If the brushes are shifted by an angle `beta` (mechanical degrees)
#     off the geometrical neutral axis, the armature MMF splits into:
#
#         demagnetising    = (2 * beta / 180) * AT_a/pole
#         cross-magnetising = AT_a/pole - demagnetising
#
#     Return a tuple (cross_mag, demag) in that order.
#
# HINT:
#     Make sure to convert `brush_shift_deg` into the fraction of a pole
#     pitch it represents.  A pole pitch covers 180 electrical degrees
#     per pole pair; for a 2-pole machine, mech deg = elec deg.  For P>2
#     multiply: elec_angle = (P/2) * mech_angle.
# ---------------------------------------------------------------------------
def armature_reaction_components(load: ArmatureLoading) -> tuple[float, float]:
    """(cross-magnetising, demagnetising) AT per pole."""
    raise NotImplementedError("TODO 2: split armature reaction by brush shift")


# ---------------------------------------------------------------------------
# TODO 3 — Magnetic neutral axis displacement (under load, zero brush
#          shift, approximate).
#
# Read: Chapter 3, "Shift of the magnetic neutral axis".
# Unlocks: tests/test_hard.py
#
# WHAT to implement:
#     For the simplified model in the chapter, the angular shift of the
#     magnetic neutral axis (in mechanical degrees) is proportional to
#     AT_a/pole divided by the main-field ampere-turns per pole:
#
#         shift_mech_deg = (AT_a_per_pole / AT_f_per_pole) * (90 / (P/2))
#
#     where the 90° factor is the one-quarter-period distance to the
#     next brush position, scaled down by pole pairs (for P=2 it's 90°,
#     for P=4 it's 45°, etc.)
#
#     Given `load` and the main-field ampere-turns per pole `AT_f_per_pole`,
#     return the shift in mechanical degrees.
# ---------------------------------------------------------------------------
def neutral_axis_shift_deg(load: ArmatureLoading, AT_f_per_pole: float) -> float:
    """Mechanical degrees by which the neutral axis moves under load."""
    raise NotImplementedError("TODO 3: neutral axis shift")
