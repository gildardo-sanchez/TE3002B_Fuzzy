---
title: Build a Mamdani inference engine
kind: assignment
session: 6
week: 3
mode: Individual or pairs
time: 4 h
code: a06_mamdani.py
---

# Assignment A06 · Build a Mamdani inference engine

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Individual or pairs | 4 h | Session 6 (deck 07) | `labs/a06_mamdani.py` | Canvas: `.py` file + short PDF report |

## Learning goals

- Execute the five stages of Mamdani inference by hand.
- Implement a generic inference engine and validate it on the class examples.
- Read a controller through its control surface.

## Part A — By hand (30 pts)

Use the **robot-speed controller** from class: distance *near* = trap$[0, 0, 0.5, 1.2]$, *medium* = tri$[0.5, 1.25, 2]$, *far* = trap$[1.3, 2, 3, 3]$ (m); heading error *small* = trap$[0, 0, 10, 35]$, *large* = trap$[15, 45, 90, 90]$ (°); output peaks *slow* 0.05, *medium* 0.25, *fast* 0.45 m/s. Rules: R1 far ∧ small → fast; R2 medium ∧ small → medium; R3 near ∨ large → slow.

1. **(15 pts)** For $d = 0.8$ m and heading error 5°: fuzzify, compute $w_1, w_2, w_3$ and the speed with Center of Maxima.
2. **(15 pts)** Crane (Von Altrock): Distance *medium* = tri$[5, 10, 30]$, *far* = trap$[10, 30, 30, 30]$ yd; Angle *zero* = tri$[-5, 0, 5]$, *pos_small* = tri$[0, 5, 50]$ °; rules R1 medium ∧ pos_small → pos_medium, R2 medium ∧ zero → zero, R3 far ∧ zero → pos_medium; peaks zero 0 kW, pos_medium 8 kW. Compute the power for Distance = 8 yd and Angle = 2°.

## Part B — Python (50 pts)

Implement `fuzzify`, `rule_strength`, `mamdani` and `control_surface` in `labs/a06_mamdani.py` (your own engine — scikit-fuzzy may only be used to *build* membership arrays). Check with `pytest tests/test_a06.py -v` — the tests reproduce the crane (6.4 kW) and the robot-speed (≈ 0.30 m/s) results from class.

Then:

1. Verify your Part A answers with the engine (CoM and centroid).
2. Plot the **control surface** speed($d$, heading) on $[0, 3] \times [0, 90]$ for CoM and for centroid.
3. Extend the controller with a **second output**, the turn rate $\omega$ (terms *left / none / right*, using the *signed* heading error), and write the rules. Plot both surfaces.

## Part C — Short report (20 pts)

1. Where is the speed surface steepest? What does that mean for the robot's behaviour?
2. Find an input where CoM and centroid differ the most and explain why.
3. Is your extended rule base complete? How did you check it?

## Rubric

| Criterion | Points |
|---|---|
| Part A | 30 |
| Part B — tests | 25 |
| Part B — surfaces and second output | 25 |
| Part C | 20 |
| **Total** | **100** |
