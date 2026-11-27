---
title: Defuzzification and your first complete FLC
kind: prereading
session: 7
week: 4
decks: 08-defuzzification, 09-fuzzy-control-printer
time: 20 min
---

# Pre-reading 7 · Defuzzification and your first complete FLC

> **Read before Session 7** (the second half is a lab: bring Python + scikit-fuzzy). ≈ 20 minutes.

## Why this matters for a roboticist

The defuzzifier decides the actual torque, voltage or speed sent to the motor. Two controllers with the same rules can behave very differently — smooth or jerky — only because of the defuzzification method.

## Key ideas

Let $\mu(z)$ be the aggregated output set on the output universe $Z$.

**Maxima methods** — use only the top of the set:

- **Height / max membership**: $z^*$ with $\mu(z^*) \ge \mu(z)\ \forall z$ (needs a unique maximum).
- **First (smallest) of maxima, Last of maxima, Mean of maxima (SOM, LOM, MOM)** — when the maximum is a plateau.

Cheap, but they ignore the shape of the set and **jump** when another rule becomes dominant → jerky control.

**Weighted average / Center of Maxima** — for symmetric output terms with peaks $\bar z_i$ and strengths $\mu_i$:
$$ z^* = \frac{\sum_i \mu_i \bar z_i}{\sum_i \mu_i}. $$
Cheap and smooth; close to the centroid.

**Centroid (center of gravity, CoG / CoA)** — the balance point of the whole area:
$$ z^* = \frac{\int \mu(z)\,z\,dz}{\int \mu(z)\,dz} \;\approx\; \frac{\sum_k \mu(z_k)\,z_k}{\sum_k \mu(z_k)}. $$
Accurate and smooth, the most used; heavier to compute; it never reaches the extremes of the output universe.

**Center of sums** — uses the area $A_i$ and centroid $\bar z_i$ of *each* clipped consequent: $z^* = \sum A_i \bar z_i / \sum A_i$ (overlaps counted twice, no union needed). **Bisector** — the $z$ that splits the area in two equal halves.

**Singleton shortcut.** With crisp sensor readings, the compositional rule of inference reduces to: $w_i = \mu_{A_i}(x_0)$; $\mu_{B'_i}(y) = \min(w_i, \mu_{B_i}(y))$; $\mu_{B'} = \max_i \mu_{B'_i}$. Just **cut** and **join** — no Cartesian products needed.

**The printer head (a 1-DOF position servo).** Input: position error $e \in [-20, 20]$ cm with terms NB, NS, Z, PS, PB; output: motor voltage $V \in [-12, 12]$ V with the same five terms; 5 rules "IF error is T THEN voltage is T". Sweeping $e$ and recording $V$ gives the **control curve**: a nonlinear static map — gentle near zero, saturating for large errors.

## Worked mini-example

At $e = 6$ cm: $\mu_{PS} = (10-6)/5 = 0.8$, $\mu_{PB} = (6-5)/5 = 0.2$. Clip PSV = tri[0, 3, 6] at 0.8 and PBV = trap[3, 6, 12, 12] at 0.2, then join.

- MOM: the top (0.8) is the interval [2.4, 3.6] → $V = 3.0$ V; SOM 2.4 V; LOM 3.6 V.
- Weighted average with peaks PS = 3, PB = 9: $(0.8\cdot3 + 0.2\cdot9)/1.0 = 4.2$ V.
- Centroid (numerical): ≈ 4.78 V.

```python
import numpy as np, skfuzzy as fuzz
v = np.linspace(-12, 12, 2401)
agg = np.fmax(np.fmin(0.8, fuzz.trimf(v, [0, 3, 6])), np.fmin(0.2, fuzz.trapmf(v, [3, 6, 12, 12])))
print([round(fuzz.defuzz(v, agg, m), 2) for m in ('centroid', 'mom', 'som', 'lom')])   # [4.78, 3.0, 2.4, 3.6]
```

## Check yourself

1. Why can a maxima method produce a "jumpy" control curve?
2. Why does the printer FLC with centroid never output +12 V, even for $e = +20$ cm?
3. Which defuzzifier would you use on an embedded microcontroller with little computing power, and why?

<details><summary>Answers</summary>

1. The output only depends on the term with the highest membership; when another rule becomes dominant, the output jumps to another plateau.
2. The centroid of PBV = trap[3, 6, 12, 12] is ≈ 8.2 V, strictly inside the set.
3. Weighted average / CoM (or a precomputed control-curve look-up table): smooth and only a few multiplications.

</details>

## Go deeper (optional)

- **[R] ch. 4** — the seven classical defuzzification methods with worked examples (the source of the in-class examples).
- **[PY] ch. 2** — defuzzification choices in control.
- **[Lee90] Part II** — comparison of defuzzification strategies for FLCs (free PDF).
