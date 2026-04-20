"""
DC-machine circuit primitives.

Only the formulae used by every chapter live here — the actual chapter
modelling (OCC curves, armature reaction, transients, etc.) belongs in
the chapter's own `src/`.
"""

from __future__ import annotations


def induced_emf_dc(
    poles: int,
    flux_per_pole_Wb: float,
    speed_rpm: float,
    armature_conductors: int,
    parallel_paths: int,
) -> float:
    """
    Induced EMF of a DC machine:

        E = (P * Phi * N * Z) / (60 * A)

    where
        P   = number of poles
        Phi = flux per pole (Wb)
        N   = speed (rpm)
        Z   = total armature conductors
        A   = number of parallel paths (A = P for lap, A = 2 for wave)
    """
    if poles <= 0 or armature_conductors <= 0 or parallel_paths <= 0:
        raise ValueError("poles, conductors, and paths must be positive")
    return (poles * flux_per_pole_Wb * speed_rpm * armature_conductors) / (60.0 * parallel_paths)


def armature_voltage_drop(armature_current_A: float, armature_resistance_ohm: float) -> float:
    """
    The Ia * Ra drop.  Signed — positive for motoring, negative for generating
    when you adopt the convention Ia positive into the machine.
    """
    return armature_current_A * armature_resistance_ohm
