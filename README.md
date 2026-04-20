<p align="center">
  <img src="docs/header.svg" alt="Direct-Current Machines — a simulation companion" width="100%"/>
</p>

> A 1956 textbook on rotating machines contains no code. This repository is what its problem sets would look like if the authors had sat down in 2026 and rewritten them as runnable simulations with a test suite that you break and then fix.

This repo is a chapter-by-chapter companion to *Direct-Current Machines* (2nd ed., Liwschitz-Garik & Whipple). For each chapter you first run a short script that makes the problem the chapter solves feel concrete and irritating, then you read the chapter, then you fill in a scaffolded Python implementation until the tests go green. The classical EMF equations, armature-reaction MMF diagrams, commutation timing, shunt-generator self-excitation, Ward-Leonard speed control — every one of them is something you will build rather than read past.

<p align="center">
  <img src="docs/pedagogy-flow.svg" alt="Pain, theory, construction" width="100%"/>
</p>

**Phase 1 — Feel the problem.** A self-contained script that runs in under five minutes. No chapter knowledge needed. It ends with a thought question that the chapter will answer.

**Phase 2 — Read the theory.** A reading guide maps what you saw in Phase 1 to the sections you should study, and tells you which parts of your code each concept unlocks.

**Phase 3 — Build.** A scaffolded `src/` package with typed interfaces and `NotImplementedError`-guarded TODOs, and a `tests/` suite that starts red and turns green as you implement. No solutions, no commented-out answers, no hidden cheats — the book *is* the solution manual.

---

## Chapter 1, worked all the way through

Chapter 1 (`ch01-dc-machine-principles/`) is built out fully as the exemplar — finished Phase 1 script, finished reading guide, complete TODO sequence (5 of them), and 24 tests progressing from basic EMF arithmetic to the multi-coil armature simulation that collapses the Phase 1 ripple. Chapters 2–4 follow the same pattern with 3 TODOs each. Chapters 5–9 are partial (Ch 5) or still empty folders (Ch 6–9) — that's the next batch to scaffold in a follow-up session. The templates to copy are already in place: look at any of Ch 1–4 for the exact structure each chapter needs.

---

## All chapters

| # | Directory | Chapter | Status |
|---|---|---|---|
| 1 | [`ch01-dc-machine-principles/`](ch01-dc-machine-principles/) | DC Machine Principles | ✅ Fully scaffolded (5 TODOs, 24 tests) |
| 2 | [`ch02-commutation-principles/`](ch02-commutation-principles/) | Commutation Principles | ✅ Scaffolded (3 TODOs) |
| 3 | [`ch03-generator-fundamentals/`](ch03-generator-fundamentals/) | Generator Fundamentals | ✅ Scaffolded (3 TODOs) |
| 4 | [`ch04-generator-characteristics/`](ch04-generator-characteristics/) | Generator Characteristics | ✅ Scaffolded (3 TODOs) |
| 5 | [`ch05-generator-characteristics-2/`](ch05-generator-characteristics-2/) | Generator Characteristics (continued) | 🟡 Phase 1 + types only |
| 6 | [`ch06-dc-motor-characteristics/`](ch06-dc-motor-characteristics/) | DC Motor Characteristics | ⬜ Empty folder |
| 7 | [`ch07-dc-motor-characteristics-2/`](ch07-dc-motor-characteristics-2/) | DC Motor Characteristics (continued) | ⬜ Empty folder |
| 8 | [`ch08-speed-control-and-efficiency/`](ch08-speed-control-and-efficiency/) | Speed Control and Efficiency | ⬜ Empty folder |
| 9 | [`ch09-motor-starting-starters-and-braking/`](ch09-motor-starting-starters-and-braking/) | Motor Starting, Starters and Braking | ⬜ Empty folder |

---

## Running it

Requires Python 3.10 or newer.

```bash
git clone https://github.com/<your-username>/liwschitz-garik-dc-machines.git
cd liwschitz-garik-dc-machines
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

From then on, for any chapter:

```bash
cd ch01-dc-machine-principles
python feel_the_problem.py          # Phase 1 — runs today, no reading needed
# read the book + reading_guide.md   # Phase 2
pytest                               # Phase 3 — red until you fill in the TODOs
```

Tests for the whole book at once:

```bash
pytest
```

---

## The shared `dcmachines/` package

Every chapter shares `dcmachines/` — a small package with the primitives nobody wants to redefine twelve times: reluctance and flux helpers, the `E = PΦNZ/60A` formula, constants like µ₀, and a matplotlib style so every figure in the book looks like it came from the same hand. These are deliberately *not* the solutions to chapter TODOs. They are the primitives the TODOs build on top of.

---

## Why this exists

Rotating-machine theory is hard to feel. EMF, armature reaction, commutation — these are dynamic phenomena trapped inside the static diagrams of a 1956 textbook. Reading Liwschitz-Garik without building anything is a lot like reading a book on swimming: you will know the strokes and still drown. This repo gives each chapter a runnable object you can poke at, break, and fix, so that the equations stop being notation and start being behaviour you have seen happen.

---

<sub>Based on *Direct-Current Machines* by Michael Liwschitz-Garik & Clyde C. Whipple, 2nd ed., D. Van Nostrand 1956. This companion repository contains no copyrighted content from the book — only original code and commentary that references it.</sub>
