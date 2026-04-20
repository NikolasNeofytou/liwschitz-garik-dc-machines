"""
Chapter 2 · Phase 1 — Feel the problem.

Chapter 1 pretended that commutation is instantaneous.  It isn't.  A real
armature coil has inductance, and the current in it cannot reverse in zero
time — the reversal has to happen during the brief interval when a brush
is shorting two commutator segments together.

This script shows what happens if you try to force an inductive coil to
reverse its current instantly.  You'll see an enormous voltage spike
across the brush — the physical manifestation of which is a visible spark.

    python feel_the_problem.py

Thought question for Chapter 2:

    The sparks melt the commutator.  How does a real DC machine force the
    coil current to cross zero SMOOTHLY in the time available — without
    destroying its own brushes?
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    # A single armature coil
    L = 0.5e-3      # H, coil inductance
    I0 = 10.0       # A, full-load current the coil was carrying
    Tc = 1.0e-3     # s, commutation period (brush crosses segment)

    t = np.linspace(0, 3 * Tc, 3000)

    # (a) "Straight-line" or ideal commutation: current varies linearly.
    #     di/dt is bounded, so v_L = L*di/dt is bounded.
    linear = np.where(t < Tc, I0 - 2 * I0 * (t / Tc), -I0)
    v_linear = -L * np.gradient(linear, t)

    # (b) Naive "instant" commutation: step from +I0 to -I0 at t = Tc/2.
    #     Modelled as a tight tanh so the derivative is finite but enormous.
    step_centre = Tc / 2
    step_width = 5e-6                 # 5 microseconds -> very steep
    instant = -I0 * np.tanh((t - step_centre) / step_width)
    v_instant = -L * np.gradient(instant, t)

    fig, axes = plt.subplots(2, 2, figsize=(11, 6.5))

    axes[0, 0].plot(t * 1000, linear, color="#1c2a44")
    axes[0, 0].set_title("Coil current — straight-line (ideal) commutation")
    axes[0, 0].set_ylabel("i  [A]")
    axes[0, 0].grid(alpha=0.3, linestyle="--")

    axes[0, 1].plot(t * 1000, instant, color="#7c1f1f")
    axes[0, 1].set_title("Coil current — naive 'instant' commutation")
    axes[0, 1].grid(alpha=0.3, linestyle="--")

    axes[1, 0].plot(t * 1000, v_linear, color="#1c2a44")
    axes[1, 0].set_title("Voltage across the coil, v = L di/dt")
    axes[1, 0].set_xlabel("time  [ms]")
    axes[1, 0].set_ylabel("v  [V]")
    axes[1, 0].grid(alpha=0.3, linestyle="--")

    axes[1, 1].plot(t * 1000, v_instant, color="#7c1f1f")
    axes[1, 1].set_title("Voltage across the coil — the sparking voltage")
    axes[1, 1].set_xlabel("time  [ms]")
    axes[1, 1].grid(alpha=0.3, linestyle="--")

    print(f"Peak coil voltage, straight-line   : {np.max(np.abs(v_linear)):8.1f} V")
    print(f"Peak coil voltage, 'instant' reversal: {np.max(np.abs(v_instant)):8.1f} V")
    print(f"Ratio                                : {np.max(np.abs(v_instant)) / np.max(np.abs(v_linear)):8.1f}x")
    print()
    print("The spike on the right is what burns a brush.  Chapter 2 tells you")
    print("how a real machine keeps itself on the left-hand curve.")

    plt.suptitle("Feel the problem: commutation is not instantaneous", y=1.00)
    plt.tight_layout()
    plt.savefig("phase1_output.png", dpi=110, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()
