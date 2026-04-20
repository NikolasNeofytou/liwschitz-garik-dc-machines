# Chapter 2 — Commutation Principles

**Textbook**: *Direct-Current Machines*, Chapter 2
**Language**: Python 3.10+
**Estimated time**: 2–3 hours

## The story

Chapter 1 treated the commutator as a perfect rectifier. Chapter 2 tells the truth: the coil that's being handed between brush segments has inductance, and forcing its current to reverse in zero time would demand an infinite voltage. You already saw the consequence in Phase 1 — a catastrophic spike that physically manifests as sparks and burnt brushes. This chapter derives the straight-line current profile a good machine approximates, the reactance voltage you have to counteract, and the role of interpoles in doing the counteracting.

## Getting started

```bash
python feel_the_problem.py   # see the sparking voltage
# read Chapter 2, consult reading_guide.md
pytest                        # work through the 3 TODOs
```

## TODO checklist

- [ ] **TODO 1** — `linear_commutation_current` → unlocks `test_basic.py`
- [ ] **TODO 2** — `resistance_commutation_current` → unlocks `test_edges.py`
- [ ] **TODO 3** — `reactance_voltage` → unlocks `test_hard.py`

## Module map

| File | Purpose | Chapter concepts |
|---|---|---|
| `src/types.py` | `CoilUnderCommutation` dataclass | L, R, I₀, Tc |
| `src/core.py` | Three functions you will write | Linear profile, resistance commutation, reactance voltage |
