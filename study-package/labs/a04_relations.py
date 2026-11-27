"""A04 — Fuzzy relations (STARTER).

A relation on X x Y is a matrix R with R[i, j] = mu_R(x_i, y_j).
Run:  pytest tests/test_a04.py -v
"""
import numpy as np


def relation_from_function(xs, ys, f):
    """Return the matrix R[i, j] = f(xs[i], ys[j]), clipped to [0, 1]."""
    raise NotImplementedError  # TODO


def r_union(R, S):
    """Element-wise max."""
    raise NotImplementedError  # TODO


def r_intersection(R, S):
    """Element-wise min."""
    raise NotImplementedError  # TODO


def r_complement(R):
    """1 - R."""
    raise NotImplementedError  # TODO


def is_reflexive(R):
    """Square matrix with R[i, i] == 1 for every i."""
    raise NotImplementedError  # TODO


def is_symmetric(R):
    """Square matrix with R == R.T."""
    raise NotImplementedError  # TODO


def projection_x(R):
    """First projection: for each x_i, max over y of R[i, :]."""
    raise NotImplementedError  # TODO


def projection_y(R):
    """Second projection: for each y_j, max over x of R[:, j]."""
    raise NotImplementedError  # TODO
