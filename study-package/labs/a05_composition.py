"""A05 — Cartesian product, composition and generalized modus ponens (STARTER).

Run:  pytest tests/test_a05.py -v
"""
import numpy as np


def cartesian(mu_a, mu_b, tnorm="min"):
    """Relation A x B: matrix [i, j] = T(mu_a[i], mu_b[j]) with T = min (default) or 'prod'.
    Hint: np.minimum.outer / np.multiply.outer."""
    raise NotImplementedError  # TODO


def maxmin(R1, R2):
    """(R1 o R2)[i, k] = max_j min(R1[i, j], R2[j, k]).
    Hint: broadcasting R1[:, :, None] with R2[None, :, :] builds all triples at once."""
    raise NotImplementedError  # TODO


def maxprod(R1, R2):
    """(R1 o R2)[i, k] = max_j R1[i, j] * R2[j, k]."""
    raise NotImplementedError  # TODO


def set_relation_composition(mu_ap, R):
    """B'(y) = max_x min(A'(x), R(x, y)) — composition of a fuzzy set with a relation."""
    raise NotImplementedError  # TODO


def gmp(mu_ap, mu_a, mu_b):
    """Generalized modus ponens with R = A x B (min).
    Return (w, mu_bp): w = max_x min(A'(x), A(x)) (degree of match) and B'(y) = min(w, B(y))."""
    raise NotImplementedError  # TODO
