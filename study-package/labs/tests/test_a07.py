import numpy as np
from a07_defuzz import centroid, bisector, mom, som, lom, weighted_average, center_of_sums, printer_flc

x = np.linspace(0, 10, 20001)
tri = lambda a, b, c: np.clip(np.minimum((x - a) / (b - a), (c - x) / (c - b)), 0, 1)


def test_cog_worked_example():
    trap = np.clip(np.minimum(np.minimum(x / 2, 1), 4 - x), 0, 1)
    mu = np.minimum(0.5, trap)
    assert np.isclose(centroid(x, mu), 2.1154, atol=2e-3)
    assert np.isclose(mom(x, mu), 2.25, atol=2e-3)
    assert np.isclose(som(x, mu), 1.0, atol=2e-3) and np.isclose(lom(x, mu), 3.5, atol=2e-3)


def test_two_rule_example():
    c1, c2 = np.minimum(.5, tri(1, 4, 7)), np.minimum(.3, tri(4, 7, 10))
    agg = np.maximum(c1, c2)
    assert np.isclose(centroid(x, agg), 5.157, atol=5e-3)
    assert np.isclose(bisector(x, agg), 4.9, atol=2e-2)
    assert np.isclose(center_of_sums(x, [c1, c2]), 5.214, atol=5e-3)
    assert np.isclose(weighted_average([.5, .3], [4, 7]), 5.125)


def test_gripper_weighted_average():
    assert np.isclose(weighted_average([.6, .4, .2, .2, 0], [2, 5, 10, 15, 20]), 8.2 / 1.4)


def test_printer_flc():
    ref = {-15: (-8.20, -9.0, -6.0), -7: (-5.91, -3.0, -1.8), 3: (1.74, 3.0, 4.2), 6: (4.78, 3.0, 3.6), 7: (5.91, 3.0, 4.2)}
    for e, (c, mo, lo) in ref.items():
        assert np.isclose(printer_flc(e, "centroid"), c, atol=0.05), e
        assert np.isclose(printer_flc(e, "mom"), mo, atol=0.05), e
        assert np.isclose(printer_flc(e, "lom"), lo, atol=0.05), e
