# Chapter 1 — DC Machine Principles

**Textbook**: *Direct-Current Machines* (Liwschitz-Garik & Whipple), Chapter 1
**Language**: Python 3.10+
**Estimated time**: 3–4 hours

## The story

A single wire loop rotating inside a steady magnetic field produces a perfectly good sinusoidal EMF — which is to say, alternating current. Every DC machine on the planet therefore contains a mechanical rectifier called a commutator that flips every negative half-cycle back to positive. Chapter 1 tells you how that contraption produces usable direct current, and why, in a real machine, the voltage at the brushes doesn't pulsate wildly the way our one-loop experiment does.

You'll build the chapter from the bottom up: Faraday's law in a single conductor → the split-ring commutator as a function → the multi-coil armature that collapses the ripple → the overall EMF equation `E = PΦNZ/60A` you'll be seeing for the rest of the book.

## Getting started

### 1. Feel the problem (before reading)

```bash
python feel_the_problem.py
```

You will see a sinusoidal loop EMF on the left and a rectified-but-pulsating brush voltage on the right. The ripple is 100% of the peak. Make a mental note of that number — you are going to watch it shrink.

### 2. Read Chapter 1

Open `reading_guide.md`. It maps what you just observed to specific sections of the chapter, and tells you which functions in `src/core.py` you'll be implementing along the way.

### 3. Build

Work through the TODOs in `src/core.py` in numerical order. Run tests after each one:

```bash
pytest -q
```

When all five TODOs are done every test passes.

## TODO checklist

- [ ] **TODO 1** — `conductor_emf` · induced EMF in a single conductor → unlocks `test_basic.py::TestConductorEMF`
- [ ] **TODO 2** — `armature_emf_dc` · the EMF equation `E = PΦNZ/60A` → unlocks `test_basic.py::TestArmatureEMF`
- [ ] **TODO 3** — `commutate` · the split-ring commutator as a function → unlocks `test_edges.py`
- [ ] **TODO 4** — `multi_coil_brush_voltage` · the multi-coil armature → unlocks `test_hard.py`
- [ ] **TODO 5** — `fractional_ripple` · ripple vs. coil count → unlocks `test_properties.py`

## Module map

| File | Purpose | Chapter concepts |
|---|---|---|
| `src/types.py` | `MachineGeometry` dataclass | Poles, flux per pole, armature conductors, parallel paths, coils |
| `src/core.py` | The five functions you will write | Faraday's law, commutator action, multi-coil armature, EMF equation, ripple |
| `tests/test_basic.py` | Scales and sanity | TODOs 1–2 |
| `tests/test_edges.py` | Edge cases of the commutator | TODO 3 |
| `tests/test_hard.py` | The Phase 1 scenario done right | TODO 4 |
| `tests/test_properties.py` | Ripple monotonicity and limit | TODO 5 |

## When you're done

Re-run `feel_the_problem.py` at the end. Then call `multi_coil_brush_voltage` with `coil_count=32` instead of `1` and plot the result yourself. You'll see the ripple disappear — this is what the textbook's figure was trying to show you.
