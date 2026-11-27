import numpy as np
from a05_composition import cartesian, maxmin, maxprod, set_relation_composition, gmp

R1 = np.array([[.4, 1, .2], [.1, 0, .5], [.9, .7, .8]])
R2 = np.array([[1, .6, .5, .4, 0], [.4, .8, .7, .3, .3], [.5, 1, .5, .2, .8]])


def test_maxmin_class_example():
    assert np.allclose(maxmin(R1, R2), [[.4, .8, .7, .4, .3], [.5, .5, .5, .2, .5], [.9, .8, .7, .4, .8]])


def test_maxprod_le_maxmin():
    assert np.all(maxprod(R1, R2) <= maxmin(R1, R2) + 1e-12)
    assert np.isclose(maxprod(R1, R2)[0, 0], 0.4)


def test_cartesian():
    a, b = np.array([.2, 1.0]), np.array([.5, .9, .1])
    assert np.allclose(cartesian(a, b), [[.2, .2, .1], [.5, .9, .1]])
    assert np.allclose(cartesian(a, b, "prod"), np.outer(a, b))


def test_gmp_equals_composition():
    x = np.linspace(0, 3, 301); y = np.linspace(0, 1, 101)
    close = 1 / (1 + np.exp(5 * (x - 1)))
    brake = 1 / (1 + np.exp(-10 * (y - .6)))
    fact = np.exp(-0.5 * ((x - 0.8) / .15) ** 2)
    w, bp = gmp(fact, close, brake)
    assert 0.5 < w < 1
    assert np.allclose(bp, set_relation_composition(fact, cartesian(close, brake)))
    singleton = (np.isclose(x, 2.5)).astype(float)
    w2, _ = gmp(singleton, close, brake)
    assert np.isclose(w2, close[np.isclose(x, 2.5)][0])
