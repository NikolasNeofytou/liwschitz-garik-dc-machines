"""
Plotting helpers so every chapter's figures look consistent.

Call `apply_textbook_style()` at the top of any matplotlib-using script.
"""

from __future__ import annotations

import matplotlib.pyplot as plt


def apply_textbook_style() -> None:
    """Set sensible defaults suitable for an engineering textbook figure."""
    plt.rcParams.update({
        "figure.figsize": (7.0, 4.5),
        "figure.dpi": 110,
        "axes.grid": True,
        "grid.alpha": 0.3,
        "grid.linestyle": "--",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "font.family": "serif",
        "font.size": 11,
        "axes.titlesize": 12,
        "axes.labelsize": 11,
        "legend.frameon": False,
    })


def engineering_axes(ax, xlabel: str, ylabel: str, title: str | None = None) -> None:
    """Label an axes object with textbook-style formatting."""
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title)
    ax.axhline(0, color="k", linewidth=0.5)
    ax.axvline(0, color="k", linewidth=0.5)
