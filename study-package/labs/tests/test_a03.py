import numpy as np
from a03_properties import support, core, alpha_cut, height, is_normal, is_convex, sigma_count, very, somewhat, not_

U = np.arange(1, 9)
mu = np.array([0.0, 0.1, 0.3, 0.5, 0.7, 0.9, 1.0, 1.0])      # "robot is surrounded" (8 sonars)


def test_support_core_cuts():
    assert list(support(U, mu)) == [2, 3, 4, 5, 6, 7, 8]
    assert list(core(U, mu)) == [7, 8]
    assert list(alpha_cut(U, mu, 0.5)) == [4, 5, 6, 7, 8]
    assert list(alpha_cut(U, mu, 0.5, strong=True)) == [5, 6, 7, 8]


def test_height_normal():
    assert height(mu) == 1.0 and is_normal(mu)
    assert not is_normal(0.8 * mu)


def test_convexity():
    assert is_convex(np.array([0, .2, .6, 1, 1, .5, .1]))
    assert not is_convex(np.array([0, .8, .3, .9, 0]))       # bimodal
    assert is_convex(mu)


def test_cardinality_and_hedges():
    assert np.isclose(sigma_count(mu), 4.5)
    assert np.allclose(very(mu), mu ** 2)
    assert np.all(somewhat(mu) >= mu - 1e-12) and np.all(very(mu) <= mu + 1e-12)
    assert np.allclose(not_(very(mu)), 1 - mu ** 2)
