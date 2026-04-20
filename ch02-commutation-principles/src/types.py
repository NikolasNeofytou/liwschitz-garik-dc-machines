"""Types for Chapter 2."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CoilUnderCommutation:
    """A single armature coil being handed from one brush segment to the next.

    Attributes
    ----------
    inductance_H : float
        Coil self-inductance.
    resistance_ohm : float
        Coil + brush-contact resistance during commutation.
    initial_current_A : float
        Current the coil was carrying just before commutation started.
    commutation_period_s : float
        How long the brush straddles both segments (Tc).
    """
    inductance_H: float
    resistance_ohm: float
    initial_current_A: float
    commutation_period_s: float

    def __post_init__(self) -> None:
        if self.inductance_H <= 0:
            raise ValueError("inductance_H must be positive")
        if self.resistance_ohm < 0:
            raise ValueError("resistance_ohm must be non-negative")
        if self.commutation_period_s <= 0:
            raise ValueError("commutation_period_s must be positive")
