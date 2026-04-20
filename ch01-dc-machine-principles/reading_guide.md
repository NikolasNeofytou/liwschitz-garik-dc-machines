# Chapter 1 — Reading Guide

You have just run `feel_the_problem.py`. The brush voltage pulsated from zero to a peak and back. Your ripple was 100% of the peak. That is the problem this chapter explains how to fix.

Open the book to Chapter 1 (**DC Machine Principles**) and read through it with the questions below in hand.

## What to look for while you read

1. **How is a voltage induced in a conductor in the first place?**
   The book derives this from Faraday's law. Notice that the sign and shape depend only on the rate of change of flux linkage — not on the wire being straight or curved, or on whether the machine is a motor or a generator.

2. **How does a rotating loop produce AC but the machine produces DC?**
   Section on the commutator. Pay close attention to the exact moment the brushes cross from one commutator segment to the next. That crossing is what flips the sign.

3. **Why does adding more coils reduce ripple?**
   Look for the figure with two or four coils and the superimposed brush-voltage waveforms. You should see the ripple collapse as the number of coils grows. This is the answer to the Phase 1 question.

4. **Which pieces of the machine do which job?**
   The book will distinguish *field system* (produces flux), *armature* (carries induced EMF), *commutator* (rectifies), *brushes* (tap the rectified voltage), and *yoke* (mechanical + magnetic return path). Know which is which before you touch `src/core.py`.

## Suggested section priorities

| Priority | Topic | Why |
|---|---|---|
| **Study carefully** | Induced EMF in a single conductor | You will implement this as `conductor_emf` |
| **Study carefully** | The commutator action | You will implement this as `commutate` |
| **Study carefully** | Multi-coil armature (ripple reduction) | You will implement this as `multi_coil_brush_voltage` |
| Skim | The historical section on early machines | Context only |
| Skim | The physical construction photographs | Useful but not implemented in code |
| **Re-read when stuck** | The EMF equation `E = PΦNZ/60A` derivation | You will implement this as `armature_emf_dc` |

## Concept → module map

| Book section | You'll implement this in |
|---|---|
| Faraday's law applied to a rotating conductor | `src/core.py` → `conductor_emf` |
| Commutator rectification | `src/core.py` → `commutate` |
| Multi-coil armature and ripple reduction | `src/core.py` → `multi_coil_brush_voltage` |
| The EMF equation of a DC machine | `src/core.py` → `armature_emf_dc` |
| Machine construction (yoke, poles, armature, commutator, brushes) | `src/types.py` → `MachineGeometry` |

## After reading

Open `src/core.py`. You will find five `TODO` blocks, each one guarded by `NotImplementedError`. Work through them in order. `tests/test_basic.py` will already run (and fail) the moment you type `pytest`. Each TODO unlocks the next test file.
