"""A10 — Fuzzy controller for the conveyor belt (STARTER).

The simulator in belt_sim.py (provided) calls controller(e, v) every step, with
  e = target - x   (m, position error of the ball)
  v = ball velocity (m/s)
and expects the belt speed command in [-1, 1] m/s.
Requirements (tests/test_a10.py): no fall, overshoot <= 5 cm, settle within 2 cm in <= 3 s,
bounded output, and odd symmetry u(-e, -v) = -u(e, v).
Run:  pytest tests/test_a10.py -v
"""
import numpy as np


def controller(e, v):
    """Your fuzzy controller. Suggested start: e and v with terms {N, Z, P}, output {NB, NS, Z, PS, PB},
    a 3x3 PD-like rule table, centroid defuzzification. Tune the widths of the terms."""
    raise NotImplementedError  # TODO
