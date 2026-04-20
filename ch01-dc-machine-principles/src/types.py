"""
Data structures for Chapter 1.

`MachineGeometry` captures everything about a DC machine's physical layout
that affects its terminal behaviour under the simplifying assumptions of
Chapter 1 (uniform air-gap flux, no armature reaction, ideal commutation).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MachineGeometry:
    """
    Geometry of a DC machine as Chapter 1 describes it.

    Attributes
    ----------
    poles : int
        Number of magnetic poles (must be even — 2, 4, 6, ...).
    flux_per_pole_Wb : float
        The useful flux Phi crossing the air gap under ONE pole, in webers.
    armature_conductors : int
        The total number of active conductors on the armature surface (Z).
        One "conductor" = one side of a coil lying in a slot.
    parallel_paths : int
        A — the number of parallel paths between the brushes.
        Lap winding: A = P.  Wave winding: A = 2.
    coil_count : int
        Number of independent coils on the armature.  Ripple falls roughly
        as 1/coil_count once coil_count is large.
    conductor_length_m : float
        Active length of a single conductor in the magnetic field (m).
    armature_radius_m : float
        Radius from shaft centre to conductor (m).
    """
    poles: int
    flux_per_pole_Wb: float
    armature_conductors: int
    parallel_paths: int
    coil_count: int
    conductor_length_m: float
    armature_radius_m: float

    def __post_init__(self) -> None:
        if self.poles <= 0 or self.poles % 2 != 0:
            raise ValueError("poles must be a positive even integer")
        if self.flux_per_pole_Wb <= 0:
            raise ValueError("flux_per_pole_Wb must be positive")
        if self.armature_conductors <= 0:
            raise ValueError("armature_conductors must be positive")
        if self.parallel_paths <= 0:
            raise ValueError("parallel_paths must be positive")
        if self.coil_count <= 0:
            raise ValueError("coil_count must be positive")
        if self.conductor_length_m <= 0:
            raise ValueError("conductor_length_m must be positive")
        if self.armature_radius_m <= 0:
            raise ValueError("armature_radius_m must be positive")
