"""
dcmachines: shared utilities for the DC Machines textbook companion.

This package holds helpers used across multiple chapters so each chapter
can focus on the concept it is teaching instead of reinventing magnetic
circuit primitives, plotting boilerplate, or constants.

Modules:
    constants   Physical constants and common machine ratings.
    magnetics   Flux, MMF, reluctance, B-H helpers.
    circuits    Armature circuit, EMF, KVL helpers.
    plotting    Matplotlib defaults so figures look consistent.
"""

from .constants import MU_0, RATED_ARMATURE_VOLTAGE
from .magnetics import reluctance, mmf_from_nI, flux_from_mmf
from .circuits import induced_emf_dc, armature_voltage_drop

__all__ = [
    "MU_0",
    "RATED_ARMATURE_VOLTAGE",
    "reluctance",
    "mmf_from_nI",
    "flux_from_mmf",
    "induced_emf_dc",
    "armature_voltage_drop",
]
