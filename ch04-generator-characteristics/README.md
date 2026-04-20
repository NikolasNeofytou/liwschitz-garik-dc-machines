# Chapter 4 — Generator Characteristics

**Textbook**: *Direct-Current Machines*, Chapter 4
**Language**: Python 3.10+
**Estimated time**: 3 hours

## The story

How does a generator turn shaft power into terminal voltage, and why is a self-excited shunt generator *not guaranteed* to wake up when you spin it? This chapter handles the open-circuit characteristic (OCC), the separately-excited generator (the simple case), the load characteristic, and the famous critical-field-resistance result that tells you whether your shunt generator will build up or stay stubbornly dead.

## Getting started

```bash
python feel_the_problem.py
# read Chapter 4, consult reading_guide.md
pytest
```

## TODO checklist

- [ ] **TODO 1** — `separately_excited_terminal_voltage` → `test_basic.py`
- [ ] **TODO 2** — `critical_field_resistance` → `test_edges.py`
- [ ] **TODO 3** — `shunt_no_load_voltage` → `test_hard.py`

## Module map

| File | Purpose |
|---|---|
| `src/types.py` | `SeparatelyExcitedGenerator`, `ShuntGenerator` |
| `src/core.py` | Three functions you write |
