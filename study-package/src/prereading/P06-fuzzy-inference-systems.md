---
title: Fuzzy inference systems (Mamdani)
kind: prereading
session: 6
week: 3
decks: 07-fuzzy-inference-examples
time: 20 min
---

# Pre-reading 6 · Fuzzy inference systems (Mamdani)

> **Read before Session 6.** ≈ 20 minutes.

## Why this matters for a roboticist

This is where all the pieces become a controller. In class we will run three complete systems: an inverted pendulum, a mobile robot choosing its speed, and Von Altrock's container crane. If you understand the five stages below, you can build any of them.

## Key ideas

**The control loop.** Read the state → fuzzify → reason with the rules → defuzzify → act → repeat. Fuzzification moves from the *numerical* level up to the *linguistic* level; inference stays linguistic; defuzzification comes back down.

**The five stages of Mamdani inference (Mamdani & Assilian, 1975)**

1. **Fuzzify** each crisp input: compute its degree in every term (singleton fuzzification).
2. **Rule strength** (firing strength): combine the antecedents of each rule with a T-norm for AND (min) or an S-norm for OR (max) → $w_i$.
3. **Implication**: cut (min) — or scale (product) — the consequent fuzzy set of each rule at $w_i$.
4. **Aggregation**: union (max) of all the clipped consequents → one fuzzy output set.
5. **Defuzzification**: one crisp command — centroid, or *Center of Maxima* (CoM) $\;y^* = \sum_k w_k\, \bar y_k / \sum_k w_k$, where $\bar y_k$ is the peak of output term $k$ and $w_k$ the largest strength of the rules that conclude it.

**Rule tables.** With two inputs and a handful of terms, the rule base is a table. For the inverted pendulum (angle θ, angular velocity ω, output cart speed) the given rules follow the pattern *speed ≈ θ + ω* — a fuzzy **PD controller**: the ω input adds damping ("the pole is already recovering, don't push").

**Completeness.** For every possible input at least one rule must fire. Otherwise the aggregated set is empty and the output is undefined — a classic bug.

## Worked mini-example — how fast should my robot go?

Inputs: obstacle distance $d$ (near = trap[0, 0, 0.5, 1.2], medium = tri[0.5, 1.25, 2], far = trap[1.3, 2, 3, 3] m) and heading error $|\theta_e|$ (small = trap[0, 0, 10, 35], large = trap[15, 45, 90, 90] °). Output speed peaks: slow 0.05, medium 0.25, fast 0.45 m/s.

- R1: IF $d$ far AND heading small → fast
- R2: IF $d$ medium AND heading small → medium
- R3: IF $d$ near OR heading large → slow

At $d = 1.6$ m, $|\theta_e| = 20°$: far 0.43, medium 0.53, near 0; small 0.6, large 0.17.
$w_1 = \min(0.43, 0.6) = 0.43$, $w_2 = \min(0.53, 0.6) = 0.53$, $w_3 = \max(0, 0.17) = 0.17$.

$$ v^* = \frac{0.43(0.45) + 0.53(0.25) + 0.17(0.05)}{0.43+0.53+0.17} \approx 0.30\ \text{m/s}. $$

## Check yourself

1. In the crane example, Distance = 12 yd gives medium = 0.9, far = 0.1, and Angle = 4° gives pos_small = 0.8, zero = 0.2. With R1 (medium ∧ pos_small → pos_medium), R2 (medium ∧ zero → zero), R3 (far ∧ zero → pos_medium), what are $w_1, w_2, w_3$?
2. With peaks zero = 0 kW and pos_medium = 8 kW, what power does CoM give?
3. Why does R3 of the robot example use OR rather than AND?

<details><summary>Answers</summary>

1. 0.8, 0.2, 0.1 (pos_medium gets max(0.8, 0.1) = 0.8).
2. $(0.2\cdot 0 + 0.8\cdot 8)/(0.2+0.8) = 6.4$ kW.
3. Either reason alone — an obstacle near *or* a sharp turn ahead — is enough to slow down.

</details>

## Go deeper (optional)

- **[MA75]** — the first fuzzy controller (a steam engine), only 13 pages.
- **[PY] ch. 2** — the complete Mamdani controller step by step, with the inverted pendulum.
- **[VA]** — the container-crane example used in class.
- **[JSM] ch. 4** — Mamdani, Sugeno and Tsukamoto inference systems compared.
- **[Saffiotti97]** — rule-based behaviours for robot navigation.
