---
title: Fuzzy AND, OR and NOT
kind: assignment
session: 2
week: 1
mode: Individual
time: 2 h
code: a02_operations.py
---

# Assignment A02 · Fuzzy AND, OR and NOT

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Individual | 2 h | Session 2 (deck 03) | `labs/a02_operations.py` | Canvas: `.py` file + short PDF report |

## Learning goals

- Apply several T-norms and S-norms and compare them.
- Verify which classical laws hold and which fail in fuzzy logic.

## Part A — By hand (30 pts)

A mobile robot is moving *fast* to degree $a = 0.7$ and the nearest obstacle is *close* to degree $b = 0.4$.

1. **(12 pts)** Fill the table:

| | min / max | product / algebraic sum | bounded (Łukasiewicz) | drastic |
|---|---|---|---|---|
| fast AND close | | | | |
| fast OR close | | | | |

2. **(6 pts)** Order the four AND results from smallest to largest. Which T-norm is the most "optimistic"?
3. **(6 pts)** Verify De Morgan's law $1 - S(a,b) = T(1-a, 1-b)$ for the algebraic pair with these numbers.
4. **(6 pts)** Compute $\mu_{\text{close}\,\cap\,\overline{\text{close}}}$ and $\mu_{\text{close}\,\cup\,\overline{\text{close}}}$ for $b = 0.4$ with min/max/1−μ. Which classical laws are violated?

## Part B — Python (50 pts)

Complete `labs/a02_operations.py` (complement, four T-norms, four S-norms, `de_morgan_holds`, `contradiction_violation`, `excluded_middle_violation`). All functions must work element-wise on NumPy arrays. Check with `pytest tests/test_a02.py -v`.

Then, on $x \in [0, 10]$ with $A$ = trimf$[1, 4, 7]$ and $B$ = trapmf$[4, 6, 8, 10]$:

1. Plot in one figure (2×2 subplots) $A \cup B$ and $A \cap B$ for the min/max and the product/algebraic-sum pairs.
2. Show numerically (with `de_morgan_holds`) which of these pairs satisfy De Morgan: (min, max), (product, algebraic sum), (bounded, bounded), (product, max).
3. Plot $A \cup \overline{A}$ and $A \cap \overline{A}$ and mark where they are furthest from the crisp result.

## Part C — Short report (20 pts)

1. In a rule "IF obstacle is close AND speed is fast THEN brake hard", what practical difference would you expect between using min and product for AND? (Think about how the firing strength changes when only one input changes.)
2. Explain with your own robot example why the failure of the law of contradiction is *useful*.

## Rubric

| Criterion | Points |
|---|---|
| Part A — correct table and checks | 30 |
| Part B — all tests pass | 30 |
| Part B — plots and De Morgan study | 20 |
| Part C | 20 |
| **Total** | **100** |
