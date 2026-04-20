"""Types for Chapter 5."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Literal


@dataclass(frozen=True)
class CompoundGenerator:
    """A compound generator (shunt + series fields on each pole).

    compound_type='cumulative'    : series MMF adds to shunt MMF
    compound_type='differential'  : series MMF subtracts from shunt MMF
    """
    armature_resistance_ohm: float
    series_resistance_ohm: float
    shunt_resistance_ohm: float
    # OCC gives E for a COMBINED equivalent field current I_eq.
    occ: Callable[[float], float]
    series_turns: int
    shunt_turns: int
    compound_type: Literal["cumulative", "differential"] = "cumulative"

    def __post_init__(self) -> None:
        if self.compound_type not in ("cumulative", "differential"):
            raise ValueError("compound_type must be 'cumulative' or 'differential'")
        if self.shunt_turns <= 0 or self.series_turns < 0:
            raise ValueError("turns must be non-negative (shunt must be > 0)")
