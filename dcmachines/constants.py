"""Physical constants and common DC-machine ratings used throughout the book."""

import math

# Permeability of free space (H/m)
MU_0: float = 4 * math.pi * 1e-7

# A commonly used rating in the textbook's worked examples.
# Many Indian engineering DC-machine exercises use 220 V as the "standard" rating.
RATED_ARMATURE_VOLTAGE: float = 220.0  # volts

# Conversion factor used when the textbook writes speed N in rpm and angular
# velocity omega in rad/s.  omega = 2*pi*N/60
RPM_TO_RAD_PER_SEC: float = 2 * math.pi / 60.0
