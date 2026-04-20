"""
Chapter 3 · Phase 1 — Feel the problem.

Chapter 1 gave you a single current-free rotating loop in a main field,
and it all looked clean.  Now put LOAD on the armature.  The armature
conductors, carrying current, produce their own magnetic field — and
that field distorts the clean main-field distribution you had before.

This script overlays three flux distributions around the air gap:
    (a) the main field alone (no load),
    (b) the armature MMF alone (cross-magnetising),
    (c) the resultant — what actually lives in the air gap under load.

    python feel_the_problem.py

Thought question for Chapter 3:

    Look at where the resultant flux peaks under load.  It has shifted!
    The magnetic neutral axis — the angle at which brushes should sit to
    commutate coils that carry zero EMF — has moved from where it was at
    no load.  Chapter 3 works out by exactly how much, and what that
    shift implies for the machine's behaviour.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    # Angle around the air gap, one full mechanical revolution of a 2-pole machine
    theta = np.linspace(0, 2 * np.pi, 2000)

    # (a) Main field alone: strongest under the pole centres, zero at the neutral axis.
    main_field = np.cos(theta)

    # (b) Armature MMF: a triangular wave that peaks at the brush axis (90 degrees
    #     from the main poles — i.e. at the geometrical neutral axis).  The
    #     textbook draws this as a piecewise linear distribution.
    armature_mmf = 0.6 * np.where(
        theta < np.pi,
        (2 * theta / np.pi) - 1,               # ramp up over the first half
        3 - (2 * theta / np.pi),               # ramp down over the second half
    )

    # (c) Resultant
    resultant = main_field + armature_mmf

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(np.degrees(theta), main_field, label="Main field alone", color="#1c2a44")
    ax.plot(np.degrees(theta), armature_mmf, label="Armature MMF (under load)",
            color="#7c1f1f", linestyle="--")
    ax.plot(np.degrees(theta), resultant, label="Resultant (what the air gap sees)",
            color="#2f6b3e", linewidth=2)
    ax.axhline(0, color="k", linewidth=0.4)
    ax.set_xlabel("angle around the air gap [deg]")
    ax.set_ylabel("flux density (normalised)")
    ax.set_title("Armature reaction: the main field, alone and disturbed")
    ax.legend(loc="lower right")
    ax.grid(alpha=0.3, linestyle="--")

    peak_angle_noload = np.degrees(theta[np.argmax(main_field)])
    peak_angle_loaded = np.degrees(theta[np.argmax(resultant)])
    shift = peak_angle_loaded - peak_angle_noload

    print(f"Peak flux angle, no load:  {peak_angle_noload:6.1f}°")
    print(f"Peak flux angle, loaded :  {peak_angle_loaded:6.1f}°")
    print(f"Shift due to armature reaction: {shift:+.1f}°")
    print()
    print("That shift is what Chapter 3 calls the displacement of the")
    print("magnetic neutral axis.  Brushes have to shift with it — or the")
    print("interpole has to cancel it.  Read on.")

    plt.tight_layout()
    plt.savefig("phase1_output.png", dpi=110, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()
