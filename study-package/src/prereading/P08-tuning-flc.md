---
title: Tuning a fuzzy controller
kind: prereading
session: 8
week: 4
decks: 10-tuning-flc
time: 15 min
---

# Pre-reading 8 · Tuning a fuzzy controller

> **Read before Session 8** (lab session). ≈ 15 minutes.

## Why this matters for a roboticist

A first rule base rarely gives the response you want. Tuning a fuzzy controller is like tuning a PID — but the knobs are different: MF widths, number of terms, rules and the defuzzifier. Knowing what each knob does saves hours of trial and error.

## Key ideas

**The plant used in the lab.** The printer head is modelled as

$$ \frac{P(s)}{V(s)} = \frac{k}{(s+a)(s+b)}, $$

a type-0 second-order system. With a proportional controller $u = K_p e$, the closed-loop characteristic equation is $s^2 + (a+b)s + ab + kK_p = 0$ and the **steady-state error** for a reference $r$ is

$$ e_{ss} = \frac{ab}{ab + kK_p}\, r. $$

Raising $K_p$ reduces $e_{ss}$ but lowers the damping ($\zeta = \frac{a+b}{2\sqrt{ab + kK_p}}$) → more overshoot. The actuator saturates at ±12 V.

**The fuzzy controller as a nonlinear gain.** For a single-input FLC, the control curve $V = f(e)$ *is* the controller. Its **local slope** near $e=0$ plays the role of $K_p$ for small errors; its saturation level is the maximum effort for large errors.

**What each knob does**

| Knob | Effect on the control curve | Effect on the response |
|---|---|---|
| Narrower "Zero" error term | steeper near 0 (higher local gain) | less $e_{ss}$, faster, risk of oscillation |
| Wider "Zero" error term | flatter near 0 | more $e_{ss}$, smoother, slower |
| Fewer terms (3 instead of 5) | coarser, more linear | simpler, less shaping freedom |
| Output terms closer to ±12 V | higher saturation | faster large moves |
| MOM / LOM / SOM defuzzifier | staircase | jerky actuator |
| Centroid / CoM | smooth | smooth actuator |

**Adding inputs.** A single-input FLC is a nonlinear P controller, so it inherits the steady-state error of P control on a type-0 plant. Adding the change of error $\Delta e$ gives a fuzzy PD (damping); a fuzzy PI (using $\Delta e$ to change $u$ incrementally) removes $e_{ss}$.

**Summary from the module.** Fuzzy control does not require identifying, approximating or linearising the model — but it needs good linguistic rules from an expert, careful tuning, and simulation to check performance.

## Worked mini-example

With $k = 30$, $a = 2$, $b = 6$ (so $ab = 12$) and $r = 10$ cm:

| $K_p$ | $e_{ss} = \frac{12}{12 + 30K_p}\,10$ | $\zeta$ |
|---|---|---|
| 0.5 | 4.44 cm | 0.77 |
| 0.8 | 3.33 cm | 0.67 |
| 2.0 | 1.67 cm | 0.47 |

## Check yourself

1. Why does $e_{ss}$ depend on the reference value $r$ and not on where the head starts?
2. You narrow the Zero term from ±5 cm to ±2 cm. Predict two changes in the step response.
3. Which second input would you add to remove the steady-state error?

<details><summary>Answers</summary>

1. With $v = 0$ the plant rests at $p = 0$; a P controller needs a non-zero error to produce the voltage that holds $p = r$, and that voltage is proportional to $r$.
2. Smaller steady-state error and faster response, but possibly more overshoot/oscillation.
3. Use the change of error (or the integral of the error) with an incremental (PI-type) rule base.

</details>

## Go deeper (optional)

- **[PY] ch. 3** — case studies in design and implementation (tuning in practice).
- **[DHR]** — the chapters on design parameters of FLCs and the FLC as a nonlinear PID-type controller.
- **[Lee90] Part I** — the section on design parameters of a fuzzy logic controller (free PDF).
