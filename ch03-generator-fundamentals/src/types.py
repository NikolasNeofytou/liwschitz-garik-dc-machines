"""Types for Chapter 3 — Generator Fundamentals."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ArmatureLoading:
    """Describes how heavily an armature is loaded.

    Attributes
    ----------
    armature_current_A : float
        Total armature current Ia.
    armature_conductors : int
        Total conductors Z.
    parallel_paths : int
        A (=P for lap, =2 for wave).
    poles : int
        Number of poles P.
    brush_shift_deg : float
        Mechanical-angle brush shift off the geometrical neutral axis.
        Positive = shift in the direction of rotation (generator convention).
    """
    armature_current_A: float
    armature_conductors: int
    parallel_paths: int
    poles: int
    brush_shift_deg: float = 0.0

    def __post_init__(self) -> None:
        if self.armature_current_A < 0:
            raise ValueError("armature_current_A must be non-negative")
        if self.armature_conductors <= 0 or self.parallel_paths <= 0 or self.poles <= 0:
            raise ValueError("Z, A, P must be positive")
