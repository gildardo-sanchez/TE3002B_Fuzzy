"""A08 — Tuning a fuzzy controller for the printer head (STARTER).

Plant: P(s)/V(s) = k / ((s + a)(s + b))  with k = 30, a = 2, b = 6 (adapt to your notebook if needed).
Run:  pytest tests/test_a08.py -v
"""
import numpy as np


def simulate(controller, p0=-10.0, ref=10.0, T=4.0, dt=0.002, k=30.0, a=2.0, b=6.0, vmax=12.0):
    """Closed-loop simulation with Euler integration of  p'' + (a + b) p' + a b p = k u,
    where u = clip(controller(ref - p), -vmax, vmax).  Return (t, p, u) as NumPy arrays."""
    raise NotImplementedError  # TODO


def metrics(t, p, ref, p0=None, band=0.02):
    """Return {'ess': ref - p[-1],
               'overshoot': how far p goes beyond its FINAL value p[-1] (cm, 0 if never),
               'settling_time': first time after which |p - p[-1]| stays within band * |ref - p0|}."""
    raise NotImplementedError  # TODO


def p_controller(kp):
    """Return a function e -> kp * e."""
    raise NotImplementedError  # TODO


def fuzzy_controller(zero_halfwidth=5.0, n_terms=5, method="centroid"):
    """Single-input FLC (error -> voltage). The 'Zero' error term is tri[-z, 0, z] with z = zero_halfwidth;
    neighbours scale with z (5 terms: NB, NS, Z, PS, PB at -2z, -z, 0, z, 2z; 3 terms: N, Z, P).
    Build the control curve once over e in [-20, 20] and return a function that interpolates it (np.interp)."""
    raise NotImplementedError  # TODO
