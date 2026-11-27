---
title: Neuro-fuzzy systems — Sugeno models and ANFIS
kind: prereading
session: 9
week: 5
decks: 11-neuro-fuzzy-anfis
time: 25 min
---

# Pre-reading 9 · Neuro-fuzzy systems — Sugeno models and ANFIS

> **Read before Session 9.** ≈ 25 minutes.

## Why this matters for a roboticist

Tuning membership functions by hand (Session 8) is slow. When you have **data** — logged sensor readings, a calibration table, recordings of a human operator — a neuro-fuzzy system can *learn* its membership functions and rule outputs, and still be read afterwards as IF–THEN rules. Typical robotics uses: sensor calibration, learning an inverse model, imitating an operator, auto-tuning controllers.

## Key ideas

**Takagi–Sugeno–Kang (TSK) models.** The consequent is a *function* instead of a fuzzy set. First order, two inputs:

> Rule $i$: IF $x$ is $A_i$ AND $y$ is $B_i$ THEN $f_i = p_i x + q_i y + r_i$

$$ f = \frac{\sum_i w_i f_i}{\sum_i w_i} = \sum_i \bar w_i f_i, \qquad \bar w_i = \frac{w_i}{\sum_j w_j}. $$

No defuzzification of shapes is needed. Zero order ($f_i = r_i$) is equivalent to a Mamdani system with singleton outputs and weighted-average defuzzification.

**ANFIS (Jang, 1993)** writes a first-order Sugeno system as a 5-layer feed-forward network:

| Layer | Nodes | Output | Parameters |
|---|---|---|---|
| L1 | one per MF | $\mu_{A_i}(x)$, $\mu_{B_i}(y)$ | **premise** (e.g. centre, width) — adaptive |
| L2 | Π, one per rule | $w_i = \mu_{A_i}(x)\,\mu_{B_i}(y)$ | — |
| L3 | N | $\bar w_i = w_i / \sum w$ | — |
| L4 | one per rule | $\bar w_i f_i$ | **consequent** $(p_i, q_i, r_i)$ — adaptive |
| L5 | Σ | $\sum_i \bar w_i f_i$ | — |

**Hybrid learning.**

- *Forward pass*: with the premise parameters fixed, the output is **linear** in the consequent parameters → solve them in one shot by **least squares**.
- *Backward pass*: with the consequents fixed, update the premise parameters by **gradient descent** on $E = \sum_k (y_k - \hat y_k)^2$. Smooth MFs (Gaussian, bell) are needed because the gradient must exist.

**Design choices.** Grid partition with $m$ MFs per input and $n$ inputs gives $m^n$ rules (curse of dimensionality) — clustering is the alternative. Always keep a validation/test split and stop when validation error rises. If an expert is available, initialise with the expert's MFs: that is the advantage over a plain neural network.

## Worked mini-example — calibrating an IR range sensor

Two rules for distance $d$ (m) from the sensor voltage $V$:
R1: IF $V$ is low (Gaussian, $c=0.8$, $\sigma=0.4$) THEN $d_1 = -0.5V + 0.9$;
R2: IF $V$ is high (Gaussian, $c=2.2$, $\sigma=0.4$) THEN $d_2 = -0.05V + 0.2$.

At $V = 1.0$ V: $w_1 = e^{-0.125} = 0.883$, $w_2 = e^{-4.5} = 0.011$ → $\bar w_1 = 0.988$, $\bar w_2 = 0.012$; $d_1 = 0.4$, $d_2 = 0.15$ → $d \approx 0.397$ m.

## Check yourself

1. How many premise and consequent parameters does a first-order ANFIS with 2 inputs, 3 Gaussian MFs per input and a full grid have?
2. Why can the consequent parameters be found by least squares but not the premise parameters?
3. Compute the output of the mini-example at $V = 1.5$ V.

<details><summary>Answers</summary>

1. Rules $3^2 = 9$. Premise: 6 MFs × 2 = 12. Consequent: 9 × 3 = 27. Total 39.
2. The output is linear in $(p_i, q_i, r_i)$ for fixed $\bar w_i$, but nonlinear in the MF centres and widths.
3. $V=1.5$ is equidistant from both centres → $\bar w_1 = \bar w_2 = 0.5$; $d_1 = 0.15$, $d_2 = 0.125$ → $d = 0.1375$ m.

</details>

## Go deeper (optional)

- **[Jang93]** — the original ANFIS paper (sections II–IV).
- **[JSM] ch. 12** — ANFIS, hybrid learning and examples.
- **[TS85]** — the Takagi–Sugeno model and fuzzy identification.
- **[PY] ch. 5** — fuzzy identification and estimation (least squares and gradient methods).
- **[VA]** — the NeuroFuzzy part of the course reference.
