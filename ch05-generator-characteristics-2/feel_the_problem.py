"""
Chapter 5 · Phase 1 — Feel the problem.

Four generator types, four completely different load-voltage curves:

    - Separately-excited : V droops slowly (mostly Ia*Ra)
    - Shunt              : V droops faster (field weakens as V drops)
    - Series             : V RISES with load then collapses (self-boosting)
    - Cumulative compound: V stays almost FLAT (series boosts as load rises)
    - Differential compound: V droops even steeper than shunt

This script plots all five on the same axes using toy parameters, so you
can see why a cumulative-compound generator is the standard choice for
supplying a long feeder with a voltage drop to compensate.

    python feel_the_problem.py

Thought question for Chapter 5:

    "Flat-compound" is a specific design choice — the number of series
    turns is picked so the series-field boost EXACTLY offsets the shunt
    droop at full load.  Over-compounded machines over-compensate and
    actually rise with load.  When would you want each one?
"""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    I = np.linspace(0, 60, 300)
    V0 = 240.0          # no-load shunt-field EMF
    Ra = 0.4
    Rs = 0.05            # series-field winding resistance

    # Simplified load characteristics — good enough to show the shapes.
    V_sep  = V0 - I * Ra                                    # separately-excited
    V_shunt = V0 - I * Ra - 0.15 * I                         # shunt (extra droop)
    V_cum  = V0 - I * Ra - 0.15 * I + 0.35 * I              # cumulative compound
    V_diff = V0 - I * Ra - 0.15 * I - 0.35 * I              # differential compound
    V_series = np.where(I > 0,
                        (V0 * (I / (I + 10.0))) - I * (Ra + Rs),   # rises then saturates
                        np.zeros_like(I))

    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.plot(I, V_sep,   label="Separately-excited", color="#1c2a44")
    ax.plot(I, V_shunt, label="Shunt",               color="#2f6b3e")
    ax.plot(I, V_cum,   label="Cumulative compound", color="#7c1f1f", linewidth=2)
    ax.plot(I, V_diff,  label="Differential compound", color="#b08545")
    ax.plot(I, V_series, label="Series",             color="#6a4fb3", linestyle="--")
    ax.axhline(V0, color="k", linewidth=0.4, linestyle=":")
    ax.set_xlabel("armature / line current  [A]")
    ax.set_ylabel("terminal voltage V  [V]")
    ax.set_title("V–I characteristics of the five DC generator types")
    ax.legend(loc="lower left")
    ax.grid(alpha=0.3, linestyle="--")
    ax.set_ylim(0, 320)

    plt.tight_layout()
    plt.savefig("phase1_output.png", dpi=110, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()
