"""Types for Chapter 4 — generator characteristics."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class SeparatelyExcitedGenerator:
    """A DC generator whose field is supplied externally."""
    armature_resistance_ohm: float
    field_current_A: float
    # The OCC is provided as a callable E(If) measured at the rated speed.
    occ: Callable[[float], float]

    def __post_init__(self) -> None:
        if self.armature_resistance_ohm < 0:
            raise ValueError("armature_resistance_ohm must be non-negative")


@dataclass(frozen=True)
class ShuntGenerator:
    """A DC generator whose field is self-excited through R_f across its brushes."""
    armature_resistance_ohm: float
    field_resistance_ohm: float
    occ: Callable[[float], float]

    def __post_init__(self) -> None:
        if self.armature_resistance_ohm < 0:
            raise ValueError("armature_resistance_ohm must be non-negative")
        if self.field_resistance_ohm <= 0:
            raise ValueError("field_resistance_ohm must be positive")
