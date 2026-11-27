---
title: Membership functions in depth
kind: prereading
session: 3
week: 2
decks: 04-membership-functions
time: 20 min
---

# Pre-reading 3 · Membership functions in depth

> **Read before Session 3.** ≈ 20 minutes.

## Why this matters for a roboticist

The membership functions (MFs) *are* the controller's perception: they decide what "close", "fast" or "battery low" mean in numbers. Choosing their shape, width and overlap is the main design decision when you build — and later tune — a fuzzy controller.

## Key ideas

**Vocabulary** for a fuzzy set $A$ on $X$:

- **Support**: $\{x \mid \mu_A(x) > 0\}$ — where the term applies at all.
- **Core**: $\{x \mid \mu_A(x) = 1\}$ — where it applies fully.
- **Boundary**: $\{x \mid 0 < \mu_A(x) < 1\}$ — partial membership.
- **Height**: $\max_x \mu_A(x)$; $A$ is **normal** if its height is 1.
- **α-cut**: the crisp set $A_\alpha = \{x \mid \mu_A(x) \ge \alpha\}$ (strong α-cut with $>$). α-cuts are the bridge back to crisp logic: "switch to escape mode when $\mu_{\text{surrounded}} \ge 0.5$" is an α-cut.
- **Convex**: every α-cut is an interval (the MF never goes down and then up again).
- **Fuzzy singleton**: support is a single point with $\mu = 1$. We use singletons to represent crisp sensor readings.

**The five shapes**

| Shape | Parameters | Formula |
|---|---|---|
| Triangular | $a \le b \le c$ | $\max\big(\min(\frac{x-a}{b-a}, \frac{c-x}{c-b}), 0\big)$ |
| Trapezoidal | $a \le b \le c \le d$ | $\max\big(\min(\frac{x-a}{b-a}, 1, \frac{d-x}{d-c}), 0\big)$ |
| Gaussian | centre $c$, width $\sigma$ | $e^{-\frac12 ((x-c)/\sigma)^2}$ |
| Generalized bell | width $a$, slope $b$, centre $c$ | $1/(1 + \lvert (x-c)/a \rvert^{2b})$ |
| Sigmoid | slope $a$, crossover $c$ | $1/(1 + e^{-a(x-c)})$ |

Shoulders at the ends of a universe are trapezoids with $a=b$ or $c=d$ (e.g. "near" = trap[0, 0, 0.5, 1.2]). The sigmoid's sign of $a$ gives the direction: $a>0$ for "far", $a<0$ for "near".

**Hedges** modify a term: *very* $A$ → $\mu_A^2$ (concentration, narrower), *more or less* $A$ → $\sqrt{\mu_A}$ (dilation, wider), *not* $A$ → $1-\mu_A$.

**Notation.** On a discrete universe: $A = \sum_i \mu_A(x_i)/x_i$; on a continuous one: $A = \int_X \mu_A(x)/x$. Here "∑", "∫" and "+" mean *union* and "/" is only a separator — not arithmetic!

**Choosing an MF.** (1) Look at the data (histogram); without a clear pattern start with triangles/trapezoids. (2) Start simple; move to Gaussians if needed. (3) Compare candidates empirically with an error metric. For control: 3–7 terms per variable, neighbours overlapping so that the degrees sum ≈ 1, narrower terms near zero error for precision.

## Worked mini-example

Battery level on $U = \{0, 10, \dots, 100\}$ %, term *low*:

$$ \text{low} = 1/0 + 1/10 + 0.9/20 + 0.7/30 + 0.4/40 + 0.1/50 + 0/60 + \dots $$

Support = {0,…,50}; core = {0, 10}; 0.5-cut = {0, 10, 20, 30}; height = 1 (normal); scalar cardinality $\sum\mu = 4.1$. *Very low*: $1, 1, 0.81, 0.49, 0.16, 0.01, 0,\dots$ — its 0.5-cut shrinks to {0, 10, 20}.

## Check yourself

1. For A = trap[2, 4, 6, 9], give the support, core and 0.5-cut.
2. Why is the support of a Gaussian MF the whole universe?
3. "About 50 cm from the wall" is $\mu(x) = 1/(1 + ((x-50)/5)^4)$. Which family and parameters?

<details><summary>Answers</summary>

1. Support (2, 9); core [4, 6]; 0.5-cut [3, 7.5].
2. $e^{-z^2/2} > 0$ for every finite $z$: it never reaches exactly 0 (numerically you need a tolerance).
3. Generalized bell with $a = 5$, $b = 2$ (because $2b = 4$), $c = 50$.

</details>

## Go deeper (optional)

- **[R] ch. 4** — properties of membership functions, fuzzification (and a preview of defuzzification).
- **[KY] ch. 1–2** — α-cuts, convexity, normality, representation theorems.
- **[PY] ch. 2** — membership functions from the control point of view.
- **[Zadeh73]** — where linguistic variables and hedges were introduced.
