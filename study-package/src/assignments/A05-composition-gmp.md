---
title: Composition and generalized modus ponens
kind: assignment
session: 5
week: 3
mode: Individual or pairs
time: 3 h
code: a05_composition.py
---

# Assignment A05 · Composition and generalized modus ponens

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Individual or pairs | 3 h | Session 5 (deck 06) | `labs/a05_composition.py` | Canvas: `.py` file + short PDF report |

## Learning goals

- Compute Cartesian products and compositions of relations.
- Apply the generalized modus ponens (GMP) and relate it to the firing strength of a rule.

## Part A — By hand (35 pts)

1. **(12 pts) Chaining knowledge.** Readings $x$ = {left_close, front_close}; situations $y$ = {corridor, dead_end, open}; actions $z$ = {slow_down, turn_around}.
$$ R_1 = \begin{bmatrix} 0.8 & 0.6 & 0.1 \\ 0.3 & 0.9 & 0.2 \end{bmatrix}, \qquad R_2 = \begin{bmatrix} 0.6 & 0.2 \\ 0.9 & 1.0 \\ 0.1 & 0 \end{bmatrix}. $$
Compute $R_1 \circ R_2$ with max-min **and** with max-product. Show the min (or product) of every chain for at least one entry.
2. **(15 pts) GMP on a discrete universe.** $x \in \{0.5, 1, 1.5, 2\}$ m, $y \in \{0, 0.5, 1\}$ (brake command).
*close* $A = [1, 0.7, 0.3, 0]$, *brake hard* $B = [0, 0.5, 1]$, fact "the obstacle is about 1.5 m" $A' = [0, 0.5, 1, 0.5]$.
(a) Build $R = A \times B$ (min). (b) Compute $B' = A' \circ R$. (c) Compute $w = \max_x \min(A', A)$ and check that $B' = \min(w, B)$.
3. **(8 pts)** Repeat 2(c) for a crisp reading of exactly 1 m (singleton). What is $w$?

## Part B — Python (45 pts)

Complete `labs/a05_composition.py` and check with `pytest tests/test_a05.py -v`. Then:

1. **Collision risk.** With *fast* = sigmoid($a = 12$, $c = 0.5$) on speed [0, 1] m/s and *close* = sigmoid($a = -5$, $c = 1.0$) on distance [0, 3] m, build $A \times B$ with min and with product and plot both as surfaces or heat-maps. Mark the region where risk ≥ 0.5.
2. **GMP and sensor noise.** Rule: IF obstacle is *close* THEN brake *hard* (brake = sigmoid($a = 10$, $c = 0.6$) on [0, 1]). Model a sonar reading as a Gaussian fact centred at $d_0$ with width $\sigma$. Plot $w$ as a function of $d_0 \in [0, 3]$ for $\sigma \in \{0.01, 0.15, 0.4\}$. What does a noisier sensor do to the braking?

## Part C — Short report (20 pts)

1. Explain in words why max-min composition is "the strongest chain, where each chain is as strong as its weakest link".
2. Interpret your $w(d_0)$ plot: is it safer for a robot to model its sensor as noisier than it really is? What is the price?

## Rubric

| Criterion | Points |
|---|---|
| Part A | 35 |
| Part B — tests | 25 |
| Part B — collision-risk and noise study | 20 |
| Part C | 20 |
| **Total** | **100** |
