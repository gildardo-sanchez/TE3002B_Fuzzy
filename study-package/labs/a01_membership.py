"""A01 — Membership functions (STARTER).

Implement the five classic membership functions with NumPy (no scikit-fuzzy here!).
Every function must accept a scalar OR a NumPy array `x` and return values in [0, 1].
Run:  pytest tests/test_a01.py -v
"""
import numpy as np


def trimf(x, a, b, c):
    """Triangular MF: 0 at a, 1 at b, 0 at c (a <= b <= c).
    Hint: np.minimum of the rising and falling ramps, then np.clip to [0, 1]."""
    # TODO
    raise NotImplementedError


def trapmf(x, a, b, c, d):
    """Trapezoidal MF with feet a, d and shoulders b, c (a <= b <= c <= d).
    Must handle shoulders at the edge of the universe (a == b or c == d) without dividing by zero."""
    # TODO
    raise NotImplementedError


def gaussmf(x, c, sigma):
    """Gaussian MF: exp(-0.5 * ((x - c) / sigma)**2)."""
    # TODO
    raise NotImplementedError


def gbellmf(x, a, b, c):
    """Generalized bell: 1 / (1 + |(x - c) / a|**(2b)).  a = width, b = slope, c = centre."""
    # TODO
    raise NotImplementedError


def sigmf(x, a, c):
    """Sigmoid: 1 / (1 + exp(-a (x - c))).  Slides convention: a = slope (sign = direction), c = crossover.
    NOTE: skfuzzy.sigmf(x, b, c) uses the order (center, slope)."""
    # TODO
    raise NotImplementedError


def distance_terms(d):
    """Linguistic variable 'obstacle distance' (metres) of the robot-speed example.
    Return a dict {'near': mu, 'medium': mu, 'far': mu} with
      near = trap[0, 0, 0.5, 1.2], medium = tri[0.5, 1.25, 2.0], far = trap[1.3, 2.0, 3.0, 3.0]."""
    # TODO
    raise NotImplementedError
