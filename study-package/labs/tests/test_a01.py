import numpy as np
from a01_membership import trimf, trapmf, gaussmf, gbellmf, sigmf, distance_terms

x = np.linspace(0, 10, 1001)


def test_trimf_values():
    assert np.isclose(trimf(5, 2, 5, 8), 1.0)
    assert np.isclose(trimf(3.5, 2, 5, 8), 0.5)
    assert np.isclose(trimf(9, 2, 5, 8), 0.0)
    assert trimf(x, 2, 5, 8).shape == x.shape


def test_trapmf_values_and_shoulders():
    assert np.isclose(trapmf(5, 2, 4, 6, 9), 1.0)
    assert np.isclose(trapmf(3, 2, 4, 6, 9), 0.5)
    assert np.isclose(trapmf(7.5, 2, 4, 6, 9), 0.5)
    # left shoulder (a == b) and right shoulder (c == d) must not divide by zero
    assert np.isclose(trapmf(0, 0, 0, 2, 4), 1.0)
    assert np.isclose(trapmf(10, 6, 8, 10, 10), 1.0)


def test_smooth_shapes():
    assert np.isclose(gaussmf(2, 2, 3), 1.0)
    assert np.isclose(gaussmf(5, 2, 3), np.exp(-0.5))
    assert np.isclose(gbellmf(4, 4, 2, 0), 0.5)          # mu = 0.5 at |x - c| = a
    assert np.isclose(sigmf(5, 1, 5), 0.5)
    assert sigmf(8, 1, 5) > 0.9 and sigmf(8, -1, 5) < 0.1


def test_range_is_0_1():
    for mu in [trimf(x, 2, 5, 8), trapmf(x, 1, 3, 6, 9), gaussmf(x, 5, 1), gbellmf(x, 2, 3, 5), sigmf(x, 2, 5)]:
        assert mu.min() >= 0 and mu.max() <= 1


def test_distance_terms_partition():
    d = distance_terms(1.6)
    assert np.isclose(d["far"], 0.3 / 0.7, atol=1e-6)
    assert np.isclose(d["medium"], 0.4 / 0.75, atol=1e-6)
    assert np.isclose(d["near"], 0.0)
    assert np.isclose(distance_terms(0.2)["near"], 1.0)
