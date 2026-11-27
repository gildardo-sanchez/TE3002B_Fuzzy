---
title: Defuzzification and the printer-head FLC
kind: assignment
session: 7
week: 4
mode: Individual or pairs
time: 3–4 h
code: a07_defuzz.py
---

# Assignment A07 · Defuzzification and the printer-head FLC

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Individual or pairs | 3–4 h | Session 7 (decks 08–09) | `labs/a07_defuzz.py` (+ FLCPrinter notebook) | Canvas: `.py` + short individual report |

This assignment formalises the **FLCPrinter** lab started in class.

## Learning goals

- Compute the main defuzzification methods by hand and in code.
- Build a complete single-input FLC with singleton fuzzification (cut & join).
- Compare defuzzifiers through the control curve.

## Part A — By hand (30 pts)

Printer FLC: error terms NB = trap$[-20,-20,-10,-5]$, NS = tri$[-10,-5,0]$, Z = tri$[-5,0,5]$, PS = tri$[0,5,10]$, PB = trap$[5,10,20,20]$ (cm); voltage terms NB = trap$[-12,-12,-6,-3]$, NS = tri$[-6,-3,0]$, Z = tri$[-3,0,3]$, PS = tri$[0,3,6]$, PB = trap$[3,6,12,12]$ (V); rules "IF error is T THEN voltage is T".

1. **(12 pts)** For $e = 6$ cm: fuzzify, draw the clipped consequents and the aggregated set, and compute MOM, SOM, LOM and the weighted average (peaks PS = 3 V, PB = 9 V).
2. **(10 pts)** For $e = -7$ cm compute MOM, SOM and LOM. Why is LOM *smaller in magnitude* than MOM here, while for $e = 6$ it was larger? What does that tell you about using LOM in a controller?
3. **(8 pts)** The aggregated set of a controller is a trapezoid rising from 0 to 0.5 on [0, 1], flat at 0.5 on [1, 3.5] and falling to 0 on [3.5, 4]. Compute its centroid by decomposing the area (triangle + rectangle + triangle).

## Part B — Python (50 pts)

Complete `labs/a07_defuzz.py` (`centroid`, `bisector`, `mom`, `som`, `lom`, `weighted_average`, `center_of_sums`, `error_terms`, `voltage_terms`, `printer_flc`). Check with `pytest tests/test_a07.py -v`. Then:

1. Fuzzify $e \in \{-15, -7, 3, 6, 7\}$ and list active terms and degrees.
2. Give the voltage for those inputs with **centroid, MOM and LOM** (table).
3. Plot the **control curve** $V(e)$ for $e \in [-20, 20]$ with the five defuzzifiers in one figure. Measure the computation time of each.

## Part C — Individual report (20 pts)

What are your observations regarding the answers of the different defuzzification methods? Address smoothness, symmetry, the use of the full ±12 V range, and computation time. (Each member of a pair submits their own report.)

## Rubric

| Criterion | Points |
|---|---|
| Part A | 30 |
| Part B — tests | 25 |
| Part B — table, control curves, timing | 25 |
| Part C | 20 |
| **Total** | **100** |
