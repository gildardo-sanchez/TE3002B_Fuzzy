---
title: Membership functions for robot perception
kind: assignment
session: 1
week: 1
mode: Individual
time: 2–3 h
code: a01_membership.py
---

# Assignment A01 · Membership functions for robot perception

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Individual | 2–3 h | Session 1 (decks 01–02) | `labs/a01_membership.py` | Canvas: `.py` file + short PDF report |

## Learning goals

- Compute membership degrees by hand and explain what they mean (and what they do *not* mean).
- Implement the five classic membership functions with NumPy.
- Design a small linguistic variable for a robot sensor.

## Part A — By hand (30 pts)

Show every computation.

1. **(8 pts)** The term *close* of a sonar is the trapezoid $[0, 0, 0.4, 1.2]$ m. Compute $\mu_{\text{close}}$ at 0.3, 0.8, 1.0 and 1.5 m. Then compare with the crisp set "close ⇔ $d \le 1.0$ m": what would a braking command proportional to each one do as the robot drives from 1.5 m to 0.3 m?
2. **(10 pts)** A line follower measures the lateral error $e$ (cm) with terms *left* = trap$[-5,-5,-2,0]$, *centre* = tri$[-2,0,2]$, *right* = trap$[0,2,5,5]$. Fuzzify $e = -0.5$ and $e = 1.2$ cm (give the degree in each term). Do the degrees of each reading add up to 1? Why is that a desirable property?
3. **(8 pts)** Compute: (a) the sigmoid *far* with slope $a = 4$ and crossover $c = 1.8$ m at $d = 1.8$ and $d = 2.3$ m; (b) the generalized bell $a = 0.5$, $b = 2$, $c = 1$ at $x = 1.25$.
4. **(4 pts)** A classmate says: "$\mu_{\text{close}}(0.8) = 0.5$ means there is a 50 % chance that the obstacle is close". Correct the statement in two sentences.

## Part B — Python (50 pts)

Complete `labs/a01_membership.py`:

- `trimf`, `trapmf`, `gaussmf`, `gbellmf`, `sigmf` — vectorised (scalar or array input), values in [0, 1], shoulders ($a=b$ or $c=d$) handled without division by zero. **Do not use scikit-fuzzy here.**
- `distance_terms(d)` — the *near / medium / far* variable used in class (see the docstring).

Check your work with `pytest tests/test_a01.py -v` (5 tests). Then, in a script or notebook:

1. Plot your five functions next to the scikit-fuzzy versions with the same parameters and report the maximum absolute difference. **Careful:** `skfuzzy.sigmf(x, b, c)` uses (centre, slope).
2. Plot the three distance terms on [0, 3] m and mark the reading $d = 1.6$ m with its degrees.

## Part C — Short report (20 pts)

One page (PDF) with the two plots and answers to:

1. Which of the five shapes would you choose for (a) "battery low", (b) "joint angle around 90°", (c) "far" for an ultrasonic sensor? Justify each choice in one sentence.
2. Your *near / medium / far* terms: is there any distance where no term reaches 0.5? Is that a problem for a controller?

## Rubric

| Criterion | Points |
|---|---|
| Part A — correct values with shown work | 30 |
| Part B — all tests pass | 35 |
| Part B — comparison with scikit-fuzzy and plots | 15 |
| Part C — justified, concise answers | 20 |
| **Total** | **100** |

> Academic integrity: you may discuss ideas with classmates, but the code and the report must be your own.
