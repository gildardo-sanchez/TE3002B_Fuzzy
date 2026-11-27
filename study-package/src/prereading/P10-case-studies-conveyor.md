---
title: Case studies and the conveyor-belt challenge
kind: prereading
session: 10
week: 5
decks: 12-conveyor-belt-case-study
time: 15 min
---

# Pre-reading 10 · Case studies and the conveyor-belt challenge

> **Read before Session 10.** ≈ 15 minutes. Install the CoppeliaSim client: `pip install -U coppeliasim-zmqremoteapi-client`.

## Why this matters for a roboticist

Fuzzy control left the lab decades ago. Seeing where it succeeded — and why — helps you recognise when it is the right tool. In the last lab you will control a real-looking system in simulation: a ball on a conveyor belt in CoppeliaSim.

## Key ideas

**Industrial milestones**

- **Cement kilns** (F.L. Smidth, Denmark, around 1980): operators' rules turned into one of the first industrial fuzzy controllers [HO82].
- **Sendai subway** (Hitachi, 1987): fuzzy automatic train operation — smoother acceleration/braking and accurate stops [Sugeno85].
- **Container cranes**: anti-sway positioning that imitates expert operators [VA].
- **Consumer products and automotive**: washing machines, cameras, air conditioners, transmissions, ABS.
- **Robotics**: behaviour-based navigation, obstacle avoidance and wall following with fuzzy rules; neuro-fuzzy tuning of manipulator and UAV controllers [Saffiotti97].

The common pattern: **expert knowledge exists, an accurate model does not** (or is too costly).

**The conveyor-belt challenge.** A ball sits on a belt that spans −0.75 m … 0.75 m. You command the belt speed; the ball follows it with some lag. Goal: bring the ball to a target (0.6, −0.6 or 0 m) without overshooting past the edges, settling in about 1.5–2.5 s.

- Error only ($e = $ target − $x$, 3 rules) → a fuzzy **P** controller: faster, but overshoots because of the lag.
- Error + ball velocity ($v$, 3×3 table) → a fuzzy **PD** controller: the rule "target to the right AND already moving right → push only a little" brakes before arrival.

**CoppeliaSim via ZeroMQ.** The Python client connects to a running CoppeliaSim instance:

```python
from coppeliasim_zmqremoteapi_client import RemoteAPIClient
sim = RemoteAPIClient().require('sim')
ball = sim.getObject('/Sphere')
sim.setStepping(True); sim.startSimulation()
x = sim.getObjectPosition(ball, -1)[0]      # read the ball position, compute u, send it, then sim.step()
```

How the belt speed is set depends on the conveyor model of your CoppeliaSim version — open its script to find the exact call.

## Check yourself

1. What do the cement kiln, the subway and the crane have in common that made fuzzy control attractive?
2. Why does the velocity input reduce overshoot on the conveyor?
3. Write the rule of the 3×3 table for (e = Z, v = P) and justify it.

<details><summary>Answers</summary>

1. Skilled human operators could control them well, but accurate models were hard to obtain.
2. It adds derivative (damping) action: the controller anticipates and slows down while the ball is already approaching.
3. IF e is Z AND v is P THEN u is NS: the ball is at the target but still moving right, so move the belt slightly left to stop it.

</details>

## Go deeper (optional)

- **[Saffiotti97]** — survey of fuzzy logic in autonomous robot navigation.
- **[Sugeno85]** — collection of early industrial applications (including the Sendai subway).
- **[PY] ch. 3** — case studies in design and implementation.
- CoppeliaSim user manual, ZeroMQ remote API section: <https://manual.coppeliarobotics.com>.
