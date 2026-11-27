import numpy as np
from a04_relations import (relation_from_function, r_union, r_intersection, r_complement,
                           is_reflexive, is_symmetric, projection_x, projection_y)

R = np.array([[.8, .1, .1, .7], [0, .8, 0, 0], [.9, 1, .7, .8]])
S = np.array([[.4, 0, .9, .6], [.9, .4, .5, .7], [.3, 0, .8, .5]])


def test_union_intersection_from_class():
    assert np.allclose(r_union(R, S), [[.8, .1, .9, .7], [.9, .8, .5, .7], [.9, 1, .8, .8]])
    assert np.allclose(r_intersection(R, S), [[.4, 0, .1, .6], [0, .4, 0, 0], [.3, 0, .7, .5]])
    assert np.allclose(r_complement(r_complement(R)), R)


def test_relation_from_function():
    f = lambda x, y: min(1.0, (y - x) / 2) if y > x else 0.0
    M = relation_from_function([1, 2, 3], [1, 2, 3, 4], f)
    assert np.allclose(M, [[0, .5, 1, 1], [0, 0, .5, 1], [0, 0, 0, .5]])


def test_properties_approx_equal():
    A = relation_from_function([1, 2, 3], [1, 2, 3], lambda u, v: {0: 1, 1: .8, 2: .3}[abs(u - v)])
    assert is_reflexive(A) and is_symmetric(A)
    assert not is_symmetric(R[:, :3])


def test_projections():
    assert np.allclose(projection_x(R), [.8, .8, 1])
    assert np.allclose(projection_y(R), [.9, 1, .7, .8])
