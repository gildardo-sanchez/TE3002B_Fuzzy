---
title: Cartesian products, composition and fuzzy modus ponens
kind: prereading
session: 5
week: 3
decks: 06-practicing-fuzzy-relations
time: 20 min
---

# Pre-reading 5 · Cartesian products, composition and fuzzy modus ponens

> **Read before Session 5** (workshop session — bring Python ready). ≈ 20 minutes.

## Why this matters for a roboticist

Robots chain knowledge: *sensor readings → situation → action*. If we know how readings relate to situations ($R_1$) and how situations relate to actions ($R_2$), **composition** tells us how readings relate to actions. And the **generalized modus ponens** is exactly what a fuzzy controller computes when a noisy measurement only partially matches a rule.

## Key ideas

**Cartesian product of two fuzzy sets** — builds a relation from two sets:

$$ \mu_{A\times B}(x,y) = \min\big(\mu_A(x), \mu_B(y)\big) \quad (\text{or the product}). $$

Example: $A$ = "speed is fast" on [0, 1] m/s and $B$ = "obstacle is close" on [0, 3] m. $A \times B$ is a 2-D surface — a **collision-risk map** that is high only where both conditions hold.

**Max-min composition** of $R_1$ on $X\times Y$ and $R_2$ on $Y\times Z$:

$$ (R_1 \circ R_2)(x,z) = \max_{y}\ \min\big(R_1(x,y),\ R_2(y,z)\big). $$

It works like a matrix product with "×" replaced by **min** and "+" by **max**: *x is related to z as strongly as the strongest chain x→y→z, and each chain is as strong as its weakest link.* The **max-product** variant uses $R_1(x,y)\,R_2(y,z)$ instead of min.

**Composition of a set with a relation:** $B'(y) = \max_x \min(A'(x), R(x,y))$, written $B' = A' \circ R$.

**Generalized modus ponens (GMP).** Represent the rule "IF $x$ is $A$ THEN $y$ is $B$" as $R = A\times B$ (Mamdani). Given the fact "$x$ is $A'$":

$$ B' = A' \circ (A\times B) \;\Longrightarrow\; w = \max_x \min\big(\mu_{A'}(x), \mu_A(x)\big), \qquad \mu_{B'}(y) = \min\big(w, \mu_B(y)\big). $$

$w$ is the **degree of match** (firing strength): the consequent is **clipped** at height $w$. For a crisp reading (singleton $A'$ at $x_0$), simply $w = \mu_A(x_0)$.

**Linguistic variable** — a 5-tuple $(x, X, T(x), G, M)$: name, universe, set of terms, syntactic rule generating the terms, semantic rule assigning an MF to each term. Example: heading error on [−90°, 90°] with terms {hard_left, left, straight, right, hard_right}.

## Worked mini-example

Readings $x$ = {left_close, front_close}; situations $y$ = {corridor, dead_end, open}; actions $z$ = {slow_down, turn_around}.

$$ R_1 = \begin{bmatrix} 0.8 & 0.6 & 0.1 \\ 0.3 & 0.9 & 0.2 \end{bmatrix}, \qquad R_2 = \begin{bmatrix} 0.6 & 0.2 \\ 0.9 & 1.0 \\ 0.1 & 0 \end{bmatrix} $$

$(R_1\circ R_2)(\text{left\_close}, \text{slow\_down}) = \max(\min(0.8,0.6), \min(0.6,0.9), \min(0.1,0.1)) = \max(0.6, 0.6, 0.1) = 0.6.$

```python
import numpy as np
R1 = np.array([[.8, .6, .1], [.3, .9, .2]]); R2 = np.array([[.6, .2], [.9, 1.], [.1, 0.]])
print(np.max(np.minimum(R1[:, :, None], R2[None, :, :]), axis=1))   # [[0.6 0.6] [0.9 0.9]]
```

## Check yourself

1. Compute the max-product composition entry (front_close, slow_down).
2. Why can the max-product composition never be larger than the max-min one?
3. Rule "IF obstacle is close THEN brake hard"; the sonar reading is a singleton at 0.8 m and $\mu_{\text{close}}(0.8) = 0.5$. What does $B'$ look like?

<details><summary>Answers</summary>

1. $\max(0.3\cdot0.6,\ 0.9\cdot0.9,\ 0.2\cdot0.1) = 0.81$.
2. For $a,b \in [0,1]$, $ab \le \min(a,b)$, so every chain is weaker or equal.
3. "brake hard" clipped at height 0.5.

</details>

## Go deeper (optional)

- **[R] ch. 3** — Cartesian products and compositions (max-min, max-product) with examples.
- **[JSM] ch. 3** — compositional rule of inference and the graphical GMP.
- **[Zadeh73]** — the compositional rule of inference and linguistic variables.
- **[KY] ch. 5** — composition, properties, and relation equations.
