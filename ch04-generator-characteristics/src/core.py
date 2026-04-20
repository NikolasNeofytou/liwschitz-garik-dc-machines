"""
Chapter 4 · Core module.

Three TODOs covering separately-excited and shunt-generator characteristics.
"""

from __future__ import annotations

from .types import SeparatelyExcitedGenerator, ShuntGenerator


# ---------------------------------------------------------------------------
# TODO 1 — Terminal voltage of a separately-excited generator on load.
#
# Read: Chapter 4, "Separately-excited generator".
# Unlocks: tests/test_basic.py
#
# WHAT to implement:
#     V = E - Ia * Ra
#     where E is read off the OCC at the machine's field current.
#
# Given an armature current `load_current_A`, return the terminal voltage V.
# ---------------------------------------------------------------------------
def separately_excited_terminal_voltage(
    gen: SeparatelyExcitedGenerator,
    load_current_A: float,
) -> float:
    """V at the terminals of a separately-excited generator under load."""
    raise NotImplementedError("TODO 1: V = E - Ia*Ra")


# ---------------------------------------------------------------------------
# TODO 2 — Critical field resistance for a shunt generator to build up.
#
# Read: Chapter 4, "Critical field resistance" / "Critical speed".
# Unlocks: tests/test_edges.py
#
# WHAT to implement:
#     R_c = dE/dI_f evaluated at I_f = 0.
#     I.e. the slope of the OCC AT THE ORIGIN.  Estimate this numerically
#     from the provided OCC callable using a small If_step:
#
#         R_c ≈ [occ(If_step) - occ(0)] / If_step
#
#     Default If_step is 0.01 A.
# ---------------------------------------------------------------------------
def critical_field_resistance(gen: ShuntGenerator, If_step: float = 0.01) -> float:
    """Slope of the OCC at the origin — the largest R_f for which the machine
    can still build up."""
    raise NotImplementedError("TODO 2: slope of OCC at the origin")


# ---------------------------------------------------------------------------
# TODO 3 — No-load terminal voltage of a shunt generator (iterative solve).
#
# Read: Chapter 4, "Build-up of voltage in a shunt generator".
# Unlocks: tests/test_hard.py
#
# WHAT to implement:
#     Repeatedly apply the fixed-point iteration
#         V_{n+1} = OCC( V_n / R_f )
#     starting from a small residual `V0`.  Continue until successive
#     values differ by less than `tol`, or until `max_iter` is reached.
#     Return the converged no-load terminal voltage.
#
#     If R_f > critical, the iteration collapses to approximately zero
#     (just the residual flux EMF).  Your implementation must still
#     terminate without infinite looping.
# ---------------------------------------------------------------------------
def shunt_no_load_voltage(
    gen: ShuntGenerator,
    V0: float = 2.0,
    tol: float = 1e-4,
    max_iter: int = 500,
) -> float:
    """Converged no-load terminal voltage of a shunt generator."""
    raise NotImplementedError("TODO 3: iterate V_{n+1} = OCC(V_n / R_f)")
