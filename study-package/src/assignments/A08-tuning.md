---
title: Tuning the printer-head controller
kind: assignment
session: 8
week: 4
mode: Pairs
time: 4 h
code: a08_tuning.py
---

# Assignment A08 · Tuning the printer-head controller

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Pairs | 4 h | Session 8 (deck 10) | `labs/a08_tuning.py` (+ Adjust_FLC_Printer notebook) | Canvas: `.py` + report (one per pair) |

This assignment formalises the **Adjust_FLC_Printer** lab.

## Learning goals

- Simulate a closed loop and measure step-response metrics.
- Understand the fuzzy controller as a nonlinear gain and tune it on purpose, not by luck.

## Part A — Analysis (25 pts)

Plant $P(s)/V(s) = k/((s+a)(s+b))$ with $k = 30$, $a = 2$, $b = 6$; reference $r = 10$ cm.

1. **(10 pts)** For a P controller, derive $e_{ss}$ and the damping ratio $\zeta$ as functions of $K_p$. Evaluate them for $K_p = 0.5, 0.8, 2$.
2. **(5 pts)** Why can't any $K_p$ remove the steady-state error completely?
3. **(10 pts)** For the 5-term FLC with Zero term $\pm z$ (neighbours at $\pm z$, $\pm 2z$), estimate the slope of the control curve at $e = 0$ for $z = 5$ cm (hint: for small $e$ only Z, PS/NS fire; use the weighted average with peaks 0 and ±3 V). Which "equivalent $K_p$" does the FLC have near the target?

## Part B — Python (45 pts)

Complete `simulate`, `metrics`, `p_controller` and `fuzzy_controller` in `labs/a08_tuning.py` and check with `pytest tests/test_a08.py -v`. Reference: P controller with $K_p = 0.8$, move from −10 to +10 cm. Then:

1. Use only **three** linguistic values for error and voltage. Compare with five.
2. Make the zero-error zone **wider**, then **narrower** (at least 3 values of $z$). Show the control curves and the step responses.
3. Switch defuzzification methods: effect on computation time *and* on the response.
4. Tune the membership functions to get the **best response you can**; state your criterion (e.g. minimise $e_{ss}$ with overshoot < 1 cm).

Report a table: configuration · $e_{ss}$ · overshoot · settling time.

## Part C — Report (30 pts)

1. Explain your best design using the control curve ("near zero the slope is …, for large errors …").
2. Your FLC still has a steady-state error. Propose (and, for bonus +10, implement) a fuzzy PI or a second input that removes it.

## Rubric

| Criterion | Points |
|---|---|
| Part A | 25 |
| Part B — tests | 15 |
| Part B — experiments 1–4 with table and plots | 30 |
| Part C | 30 |
| **Total** | **100** (+10 bonus) |
