# Chapter 3 — Generator Fundamentals

**Textbook**: *Direct-Current Machines*, Chapter 3
**Language**: Python 3.10+
**Estimated time**: 3 hours

## The story

A DC generator under load is not the clean picture Chapter 1 sold you. Armature current creates its own MMF, the main-field distribution goes wonky, the magnetic neutral axis moves, and the brushes that were perfectly placed at no load are now sitting off the new zero-EMF line. This chapter introduces the bookkeeping for all of that: ampere-turns per pole, the cross-magnetising / demagnetising split when brushes are shifted, and the approximate formula for how far the neutral axis moves.

## Getting started

```bash
python feel_the_problem.py
# read Chapter 3, consult reading_guide.md
pytest
```

## TODO checklist

- [ ] **TODO 1** — `armature_ampere_turns_per_pole` → `test_basic.py`
- [ ] **TODO 2** — `armature_reaction_components` → `test_edges.py`
- [ ] **TODO 3** — `neutral_axis_shift_deg` → `test_hard.py`

## Module map

| File | Purpose |
|---|---|
| `src/types.py` | `ArmatureLoading` dataclass |
| `src/core.py` | Ampere-turns, reaction components, neutral-axis shift |
