"""A07 — Defuzzification methods + the printer-head FLC (STARTER).

Run:  pytest tests/test_a07.py -v
"""
import numpy as np


def centroid(x, mu):
    """Center of gravity: sum(x mu) / sum(mu)."""
    raise NotImplementedError  # TODO


def bisector(x, mu):
    """x that splits the area under mu into two equal halves (hint: np.cumsum)."""
    raise NotImplementedError  # TODO


def mom(x, mu):
    """Mean of maxima."""
    raise NotImplementedError  # TODO


def som(x, mu):
    """Smallest (first) of maxima."""
    raise NotImplementedError  # TODO


def lom(x, mu):
    """Largest (last) of maxima."""
    raise NotImplementedError  # TODO


def weighted_average(strengths, peaks):
    """sum(strength_i * peak_i) / sum(strength_i)."""
    raise NotImplementedError  # TODO


def center_of_sums(x, clipped_sets):
    """Each clipped consequent contributes its own area A_i and centroid xbar_i (overlaps counted twice):
    sum(A_i xbar_i) / sum(A_i). Ignore empty sets."""
    raise NotImplementedError  # TODO


# ---------------- printer-head FLC (session 7) ----------------
V = np.linspace(-12, 12, 2401)          # output universe: motor voltage


def error_terms(e):
    """Degrees of the error e (cm) in NB, NS, Z, PS, PB:
       NB = trap[-20, -20, -10, -5], NS = tri[-10, -5, 0], Z = tri[-5, 0, 5], PS = tri[0, 5, 10], PB = trap[5, 10, 20, 20].
    Return a dict {term: degree}."""
    raise NotImplementedError  # TODO


def voltage_terms():
    """Arrays over V: NB = trap[-12, -12, -6, -3], NS = tri[-6, -3, 0], Z = tri[-3, 0, 3], PS = tri[0, 3, 6],
    PB = trap[3, 6, 12, 12]. Return a dict {term: array}."""
    raise NotImplementedError  # TODO


def printer_flc(e0, method="centroid"):
    """5 rules 'IF error is T THEN voltage is T', singleton fuzzification (cut & join), then defuzzify with
    method in {'centroid', 'bisector', 'mom', 'som', 'lom'}. Return the voltage (float)."""
    raise NotImplementedError  # TODO
