---
title: Support, core, α-cuts and hedges
kind: assignment
session: 3
week: 2
mode: Individual
time: 2–3 h
code: a03_properties.py
---

# Assignment A03 · Support, core, α-cuts and hedges

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Individual | 2–3 h | Session 3 (deck 04) | `labs/a03_properties.py` | Canvas: `.py` file + short PDF report |

## Learning goals

- Characterise a fuzzy set (support, core, α-cuts, height, normality, convexity, cardinality).
- Use hedges to build new linguistic terms.
- Choose membership functions from data.

## Part A — By hand (30 pts)

The battery level of a robot is measured on $U = \{0, 10, 20, \dots, 100\}$ %. The term *low* is

$$ \text{low} = 1/0 + 1/10 + 0.9/20 + 0.7/30 + 0.4/40 + 0.1/50 + 0/60 + \dots + 0/100. $$

1. **(10 pts)** Give the support, core, 0.5-cut, strong 0.4-cut, height and scalar cardinality. Is *low* normal? Convex?
2. **(8 pts)** Compute *very low* ($\mu^2$) and *more or less low* ($\sqrt{\mu}$) and their 0.5-cuts. Explain in one sentence what the hedge does to the 0.5-cut.
3. **(6 pts)** The robot must go back to its charger "when the battery is *very low* with degree at least 0.5". Rewrite that rule as a crisp condition on the battery percentage.
4. **(6 pts)** Propose trapezoid parameters for *medium* and *high* so that *low, medium, high* form a partition (degrees add up to 1 at every point).

## Part B — Python (50 pts)

Complete `labs/a03_properties.py` and check with `pytest tests/test_a03.py -v`. Then:

1. Apply your functions to the five MF shapes of A01 on a fine grid. What happens to the *support* of a Gaussian and a sigmoid? How do you handle it numerically?
2. Plot *close*, *very close*, *far*, *more or less far* and *not very close* for an obstacle distance on [0, 3] m (close = trap$[0, 0, 0.4, 1.2]$, far = sigmoid with $a = 5$, $c = 1.8$).
3. **Choosing an MF from data.** Generate 500 noisy readings of a wall at 0.5 m: `d = np.random.default_rng(0).normal(0.5, 0.04, 500)`. Fit a triangle (from min/median/max of the data, or percentiles) and a Gaussian (mean/std) for the term *about 0.5 m*. Plot both over the histogram and argue which one you would use.

## Part C — Short report (20 pts)

1. When would you prefer a strong α-cut over an α-cut in a robot program?
2. Is *not very close* the same as *more or less far*? Use your plot to answer.

## Rubric

| Criterion | Points |
|---|---|
| Part A | 30 |
| Part B — tests | 30 |
| Part B — plots and MF-from-data study | 20 |
| Part C | 20 |
| **Total** | **100** |
