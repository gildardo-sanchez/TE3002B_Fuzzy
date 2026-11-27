"""A02 — Fuzzy set operations (STARTER).

Arguments a, b are membership degrees (scalars or NumPy arrays of the same shape).
Run:  pytest tests/test_a02.py -v
"""
import numpy as np


def complement(a):
    """Standard complement 1 - a."""
    # TODO
    raise NotImplementedError


# ---------- T-norms (fuzzy AND) ----------
def t_min(a, b):
    """Zadeh: min(a, b)."""
    raise NotImplementedError  # TODO


def t_prod(a, b):
    """Algebraic product: a * b."""
    raise NotImplementedError  # TODO


def t_luk(a, b):
    """Bounded difference (Lukasiewicz): max(0, a + b - 1)."""
    raise NotImplementedError  # TODO


def t_drastic(a, b):
    """Drastic product: b if a == 1, a if b == 1, else 0 (use np.where so it works with arrays)."""
    raise NotImplementedError  # TODO


# ---------- S-norms (fuzzy OR) ----------
def s_max(a, b):
    """Zadeh: max(a, b)."""
    raise NotImplementedError  # TODO


def s_probsum(a, b):
    """Algebraic (probabilistic) sum: a + b - a b."""
    raise NotImplementedError  # TODO


def s_luk(a, b):
    """Bounded sum: min(1, a + b)."""
    raise NotImplementedError  # TODO


def s_drastic(a, b):
    """Drastic sum: b if a == 0, a if b == 0, else 1."""
    raise NotImplementedError  # TODO


# ---------- Laws ----------
def de_morgan_holds(t, s, a, b, tol=1e-9):
    """Return True if  1 - s(a, b) == t(1 - a, 1 - b)  for every element (within tol)."""
    raise NotImplementedError  # TODO


def contradiction_violation(mu):
    """Largest value of mu_{A AND NOT A}(x) = min(mu, 1 - mu) over the universe (0 for crisp sets)."""
    raise NotImplementedError  # TODO


def excluded_middle_violation(mu):
    """Largest value of 1 - mu_{A OR NOT A}(x) = 1 - max(mu, 1 - mu) over the universe."""
    raise NotImplementedError  # TODO
