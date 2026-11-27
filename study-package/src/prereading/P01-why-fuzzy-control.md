---
title: Why fuzzy control? From crisp to fuzzy sets
kind: prereading
session: 1
week: 1
decks: 01-intro-fuzzy-control, 02-fuzzy-logic-basics
time: 20 min
---

# Pre-reading 1 · Why fuzzy control? From crisp to fuzzy sets

> **Read before Session 1.** ≈ 20 minutes. Bring your laptop with Python 3 and run `pip install scikit-fuzzy`.

## Why this matters for a roboticist

Think about how you would program a mobile robot to slow down near an obstacle. A first attempt is a threshold: *if the sonar reads less than 1.0 m, brake*. The robot then drives at full speed at 1.01 m and slams the brakes at 0.99 m — a jerky, unnatural behaviour that also wears the motors and makes the robot oscillate when the reading is noisy. A human driver never reasons like that: we think "*the obstacle is getting close, brake a bit more*". Fuzzy control is a formal way of putting that kind of graded, linguistic knowledge into a controller.

## Key ideas

**1. Conventional (model-based) control.** The classical workflow is: (1) build a mathematical model of the plant (differential equations), (2) design a controller from the model (PID, state feedback, LQR, H∞…), (3) analyse the closed loop, (4) implement and tune. The model is never perfect; it only has to be *good enough* to design a controller that works. When the plant is strongly nonlinear, poorly known or expensive to identify, steps 1–3 become the bottleneck.

**2. Fuzzy control.** Instead of starting from equations, a fuzzy logic controller (FLC) starts from **expert rules** such as

> IF the error is *big positive* AND the error is *decreasing slowly* THEN the voltage is *high*.

The controller has three blocks: **fuzzification** (numbers → degrees of linguistic terms), **inference** (evaluate the rules) and **defuzzification** (fuzzy conclusion → one number for the actuator). It is useful when the process is too complex for quantitative analysis, or when the available knowledge is qualitative or uncertain. Advantages: many rules act in parallel (graceful handling of nonlinearity), knowledge is stated linguistically, and one wrong rule is rarely fatal.

**3. Crisp sets.** A classical set $A$ on a universe $U$ can be described by its *characteristic function* $\chi_A : U \to \{0,1\}$: an element either belongs ($1$) or not ($0$). Union, intersection and complement correspond to OR, AND and NOT.

**4. Fuzzy sets (Zadeh, 1965).** A fuzzy set replaces $\{0,1\}$ by the interval $[0,1]$:

$$ A = \{ (x, \mu_A(x)) \mid x \in U \}, \qquad \mu_A : U \to [0,1]. $$

$\mu_A(x)$ is the **degree of membership** of $x$ in $A$. Every crisp set is a special fuzzy set whose membership function only takes the values 0 and 1.

> ⚠️ **Membership is not probability.** $\mu_{\text{close}}(0.9\,\text{m}) = 0.6$ means "0.9 m is close *to degree* 0.6", not "there is a 60 % chance that it is close". There is no randomness involved.

**5. Five shapes you will meet constantly.** Triangular (`trimf`), trapezoidal (`trapmf`), Gaussian (`gaussmf`), generalized bell (`gbellmf`) and sigmoidal (`sigmf`). Piecewise-linear shapes are cheap and easy to explain (the default in embedded controllers); smooth shapes are differentiable, which matters when we *train* fuzzy systems (Session 9).

## Worked mini-example

The term **close** for a sonar on $U = [0, 3]$ m is the trapezoid with parameters $[0, 0, 0.4, 1.2]$: full membership up to 0.4 m, then a linear ramp down to 0 at 1.2 m.

| distance (m) | 0.3 | 0.8 | 1.0 | 1.5 |
|---|---|---|---|---|
| crisp "close" ($d \le 1.0$) | 1 | 1 | 1 | 0 |
| fuzzy $\mu_{\text{close}}$ | 1 | 0.5 | 0.25 | 0 |

At 0.8 m: $\mu = (1.2 - 0.8)/(1.2 - 0.4) = 0.5$. A braking command proportional to $\mu_{\text{close}}$ changes smoothly as the robot approaches.

```python
import numpy as np, skfuzzy as fuzz
d = np.linspace(0, 3, 301)
close = fuzz.trapmf(d, [0, 0, 0.4, 1.2])
print(fuzz.interp_membership(d, close, 0.8))   # 0.5
```

## Check yourself

1. Name the three blocks of a fuzzy controller and what each one converts.
2. Give one robotics situation where you would try a fuzzy controller *before* a model-based one, and one where you would not.
3. For the trapezoid above, what is $\mu_{\text{close}}(1.1)$?

<details><summary>Answers</summary>

1. Fuzzification (crisp measurements → degrees of linguistic terms), inference (rules → fuzzy conclusion), defuzzification (fuzzy conclusion → crisp command).
2. Try fuzzy first: obstacle avoidance or wall following with noisy sonars, crane/arm anti-sway with operator know-how. Not first: a DC motor with an accurately identified linear model where a PID/LQR is straightforward.
3. $(1.2 - 1.1)/0.8 = 0.125$.

</details>

## Go deeper (optional)

- **[PY] ch. 1** — the cruise-control discussion of conventional vs fuzzy design used in class.
- **[Lee90] Part I, introductory sections** — the classic tutorial on why and when to use an FLC (free PDF).
- **[Zadeh65]** — the original 15-page paper; read the first four pages.
- **[R] ch. 2** — crisp sets and fuzzy sets with many drawings.
- **[Saffiotti97]** — why fuzzy logic became popular in mobile-robot navigation.
