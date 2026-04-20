# Chapter 2 — Reading Guide

Phase 1 showed you the spark. Chapter 2 tells you what to do about it.

## Concept → module map

| Book section | You'll implement in |
|---|---|
| Linear / straight-line commutation | `src/core.py` → `linear_commutation_current` |
| Resistance commutation | `src/core.py` → `resistance_commutation_current` |
| Reactance voltage (the cause of sparking) | `src/core.py` → `reactance_voltage` |
| Interpoles / commutating poles | Read carefully; not coded here — see Chapter 3 for the MMF bookkeeping |

## Questions to hold while you read

1. Why does a coil under commutation want to hold onto its current? (The answer is two words: self-inductance.)
2. Why does the textbook call the straight-line profile the "ideal"? What is it ideal with respect to?
3. In the resistance-only model (TODO 2), the current profile comes out linear *for free*. Why?
4. What is the sign of the reactance voltage, and what does that sign tell you about what kind of field the interpole has to produce?
