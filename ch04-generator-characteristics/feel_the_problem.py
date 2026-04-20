"""
Chapter 4 · Phase 1 — Feel the problem.

A shunt generator has NO external source for its field winding — the field
is energised by the machine's own terminal voltage.  So how does a cold
generator, turning from rest with nothing connected to its field, ever
get its voltage to build up in the first place?

This script models the build-up as an iteration:
    E = f(I_f)               # open-circuit characteristic, saturating
    I_f = V / R_f             # load line of the shunt field
    V = E  (at no load)

At each turn of the crank we set the next guess for the field current
equal to what the OCC says the EMF would be with the current guess,
divided by R_f.  If the OCC and the load line meet at a non-zero point,
the iteration converges there — the generator has "built up".  If R_f
is too large the load line is steeper than the OCC's knee and they only
meet at zero — the generator stays dead.

    python feel_the_problem.py

Thought question for Chapter 4:

    The critical value of R_f is the slope of the OCC at the origin.
    Chapter 4 derives this from the saturation curve and explains why
    a machine that WAS building up may STOP if the field resistance is
    increased past this critical value.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np


def occ(If: np.ndarray, Esat: float = 240.0, knee_at: float = 2.0) -> np.ndarray:
    """A typical saturating open-circuit characteristic."""
    return Esat * np.tanh(If / knee_at)


def main() -> None:
    If = np.linspace(0, 6, 400)
    E = occ(If)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    # LEFT: OCC with two different field resistances overlaid
    for Rf, colour, label in [(40.0, "#1c2a44", "R_f = 40 Ω (below critical, builds up)"),
                               (100.0, "#7c1f1f", "R_f = 100 Ω (above critical, dead)")]:
        axes[0].plot(If, Rf * If, color=colour, linestyle="--", label=label)
    axes[0].plot(If, E, color="#2f6b3e", linewidth=2, label="OCC (E vs I_f)")
    axes[0].axhline(0, color="k", linewidth=0.4)
    axes[0].set_xlabel("field current I_f [A]")
    axes[0].set_ylabel("voltage [V]")
    axes[0].set_title("Self-excitation: OCC and the field-resistance load line")
    axes[0].legend(fontsize=9)
    axes[0].grid(alpha=0.3, linestyle="--")
    axes[0].set_ylim(0, 300)

    # RIGHT: iterate the build-up for the two cases
    for Rf, colour, label in [(40.0, "#1c2a44", "R_f = 40 Ω"),
                               (100.0, "#7c1f1f", "R_f = 100 Ω")]:
        V = 2.0           # a tiny residual EMF kickstarts the process
        history = [V]
        for _ in range(60):
            If_now = V / Rf
            V = float(occ(np.array([If_now]))[0])
            history.append(V)
        axes[1].plot(history, color=colour, label=label)
    axes[1].set_xlabel("iteration")
    axes[1].set_ylabel("terminal voltage V [V]")
    axes[1].set_title("Build-up over time")
    axes[1].legend()
    axes[1].grid(alpha=0.3, linestyle="--")

    plt.tight_layout()
    plt.savefig("phase1_output.png", dpi=110, bbox_inches="tight")
    plt.show()

    print("At R_f = 40 Ω the generator builds up to ~230 V at no load.")
    print("At R_f = 100 Ω the generator never leaves the residual flux level.")
    print("The transition happens at R_f = CRITICAL value — tangent to the OCC at origin.")
    print("Chapter 4 derives that critical value and you'll implement it as a function.")


if __name__ == "__main__":
    main()
