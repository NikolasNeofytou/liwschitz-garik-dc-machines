"""
Chapter 1 · Phase 1 — Feel the problem.

Run this BEFORE reading the chapter.  No prior knowledge required; it takes
about two minutes and ends with a question that Chapter 1 will answer.

    python feel_the_problem.py

You will see two plots side by side:

    Left   A single wire loop rotating inside a steady magnetic field.
           The EMF induced in that loop is computed from Faraday's law —
           it is a pure sinusoid.

    Right  The SAME loop, but connected to the outside world through a
           pair of split-ring segments (a 'commutator') with two brushes
           sitting on the segments.  We plot the voltage the brushes see.

You should notice that the brush voltage is no longer a sinusoid.  It has
been *rectified* — every negative half-cycle has been flipped positive.
It is still lumpy, but it is DC in the sense that it never goes below zero.

The thought question the chapter will answer:

    This machine produces usable DC voltage from a rotating loop inside a
    steady field.  But the brush voltage pulsates wildly between zero and
    a peak.  Real DC machines produce nearly ripple-free DC.  What changed
    between this single-loop model and a real machine?
"""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

# We deliberately do NOT import from dcmachines here — Phase 1 must be
# standalone so the user can run it before doing any setup beyond `pip install`.


def single_loop_emf(theta_rad: np.ndarray, B: float, length: float, radius: float, omega: float) -> np.ndarray:
    """
    Faraday: EMF in a single rectangular loop rotating in a uniform field.
        e(t) = 2 * B * l * v * sin(theta)
             = 2 * B * l * (omega * r) * sin(omega * t)
    """
    v = omega * radius
    return 2.0 * B * length * v * np.sin(theta_rad)


def commutated_voltage(emf: np.ndarray) -> np.ndarray:
    """A split-ring commutator is — in the ideal, lossless, zero-overlap
    limit — nothing more than an absolute value applied to the loop's EMF."""
    return np.abs(emf)


def main() -> None:
    # Machine-ish numbers, order of magnitude realistic for a toy generator
    B = 0.8           # T, flux density in the air gap
    length = 0.10     # m, active conductor length
    radius = 0.04     # m, coil radius
    rpm = 1500
    omega = 2 * math.pi * rpm / 60.0   # rad/s

    # Two full revolutions sampled densely
    t = np.linspace(0.0, 2.0 * (2 * math.pi / omega), 2000)
    theta = omega * t

    emf = single_loop_emf(theta, B=B, length=length, radius=radius, omega=omega)
    brush = commutated_voltage(emf)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4), sharey=True)

    ax1.plot(t * 1000, emf, linewidth=1.4)
    ax1.axhline(0, color="k", linewidth=0.5)
    ax1.set_title("Loop EMF (before the commutator)")
    ax1.set_xlabel("time  [ms]")
    ax1.set_ylabel("voltage  [V]")
    ax1.grid(alpha=0.3, linestyle="--")

    ax2.plot(t * 1000, brush, linewidth=1.4, color="#7c1f1f")
    ax2.axhline(0, color="k", linewidth=0.5)
    ax2.set_title("Brush voltage (after the commutator)")
    ax2.set_xlabel("time  [ms]")
    ax2.grid(alpha=0.3, linestyle="--")

    peak = float(np.max(brush))
    mean = float(np.mean(brush))
    ripple = peak - float(np.min(brush))

    print(f"Peak brush voltage : {peak:6.3f} V")
    print(f"Mean brush voltage : {mean:6.3f} V")
    print(f"Ripple (peak-trough): {ripple:6.3f} V  ({100*ripple/peak:5.1f}% of peak)")
    print()
    print("The single-loop machine is DC-in-sign but pulsating-in-amplitude.")
    print("Chapter 1 will tell you what a real DC machine does differently —")
    print("read it, then come back and see the ripple vanish.")

    plt.suptitle("Feel the problem: what a one-loop DC generator really looks like", y=1.02)
    plt.tight_layout()
    plt.savefig("phase1_output.png", dpi=110, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()
