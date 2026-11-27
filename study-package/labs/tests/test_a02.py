import numpy as np
from a02_operations import (complement, t_min, t_prod, t_luk, t_drastic, s_max, s_probsum, s_luk, s_drastic,
                            de_morgan_holds, contradiction_violation, excluded_middle_violation)

rng = np.random.default_rng(0)
a, b = rng.random(200), rng.random(200)


def test_values():
    assert np.isclose(t_min(0.8, 0.5), 0.5) and np.isclose(t_prod(0.8, 0.5), 0.4)
    assert np.isclose(t_luk(0.8, 0.5), 0.3) and np.isclose(t_drastic(0.8, 0.5), 0.0)
    assert np.isclose(t_drastic(1.0, 0.5), 0.5)
    assert np.isclose(s_max(0.8, 0.5), 0.8) and np.isclose(s_probsum(0.8, 0.5), 0.9)
    assert np.isclose(s_luk(0.8, 0.5), 1.0) and np.isclose(s_drastic(0.0, 0.5), 0.5)


def test_tnorm_ordering():
    assert np.all(t_drastic(a, b) <= t_luk(a, b) + 1e-12)
    assert np.all(t_luk(a, b) <= t_prod(a, b) + 1e-12)
    assert np.all(t_prod(a, b) <= t_min(a, b) + 1e-12)


def test_boolean_limit():
    for x in (0.0, 1.0):
        for y in (0.0, 1.0):
            assert t_min(x, y) == t_prod(x, y) == t_luk(x, y) == float(x and y)
            assert s_max(x, y) == s_probsum(x, y) == s_luk(x, y) == float(x or y)


def test_de_morgan_dual_pairs():
    assert de_morgan_holds(t_min, s_max, a, b)
    assert de_morgan_holds(t_prod, s_probsum, a, b)
    assert de_morgan_holds(t_luk, s_luk, a, b)
    assert not de_morgan_holds(t_prod, s_max, a, b)


def test_classical_laws_fail():
    mu = np.linspace(0, 1, 101)
    assert np.isclose(contradiction_violation(mu), 0.5)
    assert np.isclose(excluded_middle_violation(mu), 0.5)
    assert contradiction_violation(np.array([0.0, 1.0, 1.0])) == 0.0
    assert np.allclose(complement(complement(a)), a)
