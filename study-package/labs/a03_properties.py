"""A03 — Properties of fuzzy sets and hedges (STARTER).

A fuzzy set is given as two arrays: the universe x (ordered) and its membership grades mu.
Run:  pytest tests/test_a03.py -v
"""
import numpy as np


def support(x, mu, eps=1e-9):
    """Elements of x with mu > eps."""
    raise NotImplementedError  # TODO


def core(x, mu, eps=1e-9):
    """Elements of x with mu >= 1 - eps."""
    raise NotImplementedError  # TODO


def alpha_cut(x, mu, alpha, strong=False):
    """Elements with mu >= alpha (or mu > alpha if strong=True)."""
    raise NotImplementedError  # TODO


def height(mu):
    """Largest membership grade (float)."""
    raise NotImplementedError  # TODO


def is_normal(mu, eps=1e-9):
    """True if the height is 1."""
    raise NotImplementedError  # TODO


def is_convex(mu, eps=1e-12):
    """True if mu(j) >= min(mu(i), mu(k)) for all i < j < k.
    Hint: on an ordered universe this means the sequence never goes DOWN and then UP again."""
    raise NotImplementedError  # TODO


def sigma_count(mu):
    """Scalar cardinality |A| = sum of the membership grades."""
    raise NotImplementedError  # TODO


def very(mu):
    """Concentration hedge: mu ** 2."""
    raise NotImplementedError  # TODO


def somewhat(mu):
    """Dilation hedge ('more or less'): sqrt(mu)."""
    raise NotImplementedError  # TODO


def not_(mu):
    """Negation: 1 - mu."""
    raise NotImplementedError  # TODO
