---
title: Fuzzy control of a conveyor belt (final lab)
kind: assignment
session: 10
week: 5
mode: Pairs
time: 5–6 h
code: a10_conveyor.py
---

# Assignment A10 · Fuzzy control of a conveyor belt (final lab)

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Pairs | 5–6 h | Session 10 (deck 12) | `labs/a10_conveyor.py`, `labs/belt_sim.py` | Canvas: code + video (≤ 1 min) + report (one per pair) |

## Learning goals

- Design a two-input fuzzy controller (fuzzy PD) from requirements.
- Validate it first in a lightweight simulator, then in CoppeliaSim.

## Requirements

Bring the ball to targets **0.6, −0.6 and 0 m** from different starting positions, with: no fall (|x| ≤ 0.75 m), overshoot ≤ 5 cm, settling within ±2 cm in ≤ 3 s, belt command in [−1, 1] m/s.

## Part A — Design by hand (20 pts)

1. **(8 pts)** Choose inputs, terms and universes; draw the membership functions.
2. **(6 pts)** Write the full rule table and justify the corner cells (N, N) and (P, P).
3. **(6 pts)** With $e$ = {N, Z, P} of half-width 0.3 m and $v$ = {N, Z, P} of half-width 1.5 m/s, evaluate the class table (N,N→NS; N,Z→NB; N,P→NB; Z,N→PS; Z,Z→Z; Z,P→NS; P,N→PB; P,Z→PB; P,P→PS) at $e = 0.15$ m, $v = 0.3$ m/s: degrees, firing strengths and the output with Center of Maxima (peaks NB −1, NS −0.5, Z 0, PS 0.5, PB 1).

## Part B — Simulation (35 pts)

Implement `controller(e, v)` in `labs/a10_conveyor.py`. The provided `belt_sim.py` reproduces the in-class widget. Check with `pytest tests/test_a10.py -v`.

1. Compare an **error-only** controller (3 rules) with your **error + velocity** controller: plots of $x(t)$ for the three targets and a metrics table (`belt_sim.performance`).
2. Plot the control surface $u(e, v)$.

## Part C — CoppeliaSim (30 pts)

Run your controller on the `controlBelt` scene through the ZeroMQ remote API (`pip install -U coppeliasim-zmqremoteapi-client`). Use stepping mode so the controller runs every simulation step. Record a short video and plot $x(t)$ for the three targets. Compare with the simulator: what is different and why?

## Part D — Report (15 pts)

Design decisions, final MFs and rule table, results, and one paragraph on what you would change to make the controller robust to a heavier ball.

## Rubric

| Criterion | Points |
|---|---|
| Part A | 20 |
| Part B — tests pass | 20 |
| Part B — comparison and surface | 15 |
| Part C — works in CoppeliaSim, video, plots | 30 |
| Part D | 15 |
| **Total** | **100** |
