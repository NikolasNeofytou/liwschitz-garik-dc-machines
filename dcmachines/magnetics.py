"""
Magnetic-circuit primitives used across chapters.

These are deliberately kept minimal — just enough that every chapter can
import them rather than redefining the same formulae.  They are NOT
solutions to chapter TODOs; chapter work builds on top of these.

Reference (textbook): Chapter 1 (DC Machine Principles), Chapter 2
(Commutation Principles), Chapter 3 (Generator Fundamentals).
"""

from __future__ import annotations

from .constants import MU_0


def reluctance(length_m: float, area_m2: float, mu_r: float = 1.0) -> float:
    """
    Reluctance R of a uniform magnetic path, in A-t/Wb.

        R = l / (mu_0 * mu_r * A)

    Parameters
    ----------
    length_m : path length in metres
    area_m2  : cross-section in m^2
    mu_r     : relative permeability (1.0 for air, ~1000-5000 for iron)
    """
    if area_m2 <= 0:
        raise ValueError("area_m2 must be positive")
    if length_m < 0:
        raise ValueError("length_m must be non-negative")
    if mu_r <= 0:
        raise ValueError("mu_r must be positive")
    return length_m / (MU_0 * mu_r * area_m2)


def mmf_from_nI(turns: int, current_A: float) -> float:
    """
    Magneto-motive force F = N * I, in ampere-turns.
    """
    if turns < 0:
        raise ValueError("turns must be non-negative")
    return turns * current_A


def flux_from_mmf(mmf_At: float, reluctance_At_per_Wb: float) -> float:
    """
    Flux Phi = F / R, in webers (Ohm's law for magnetic circuits).
    """
    if reluctance_At_per_Wb <= 0:
        raise ValueError("reluctance must be positive")
    return mmf_At / reluctance_At_per_Wb
