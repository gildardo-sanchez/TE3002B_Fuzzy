import numpy as np
from a06_mamdani import mamdani

tri = lambda a, b, c: (lambda x: float(np.clip(min((x - a) / (b - a), (c - x) / (c - b)), 0, 1)))


def trap(a, b, c, d):
    def f(x):
        l = (x - a) / (b - a) if b > a else (1.0 if x >= a else 0.0)
        r = (d - x) / (d - c) if d > c else (1.0 if x <= d else 0.0)
        return float(np.clip(min(l, 1.0, r), 0, 1))
    return f


def tri_arr(y, a, b, c):
    return np.clip(np.minimum((y - a) / (b - a), (c - y) / (c - b)), 0, 1)


def test_crane_center_of_maxima():
    inputs = {"Distance": {"medium": tri(5, 10, 30), "far": trap(10, 30, 30, 30)},
              "Angle": {"zero": tri(-5, 0, 5), "pos_small": tri(0, 5, 50)}}
    y = np.linspace(-30, 30, 1201)
    out = {"zero": tri_arr(y, -8, 0, 8), "pos_medium": tri_arr(y, 0, 8, 25)}
    rules = [{"if": [("Distance", "medium"), ("Angle", "pos_small")], "then": "pos_medium"},
             {"if": [("Distance", "medium"), ("Angle", "zero")], "then": "zero"},
             {"if": [("Distance", "far"), ("Angle", "zero")], "then": "pos_medium"}]
    p, agg, w = mamdani({"Distance": 12, "Angle": 4}, inputs, rules, y, out, defuzz="com",
                        output_peaks={"zero": 0, "pos_medium": 8})
    assert np.allclose(w, [0.8, 0.2, 0.1], atol=1e-9)
    assert np.isclose(p, 6.4, atol=1e-6)
    assert np.isclose(agg.max(), 0.8)


def test_robot_speed():
    inputs = {"Distance": {"near": trap(0, 0, .5, 1.2), "medium": tri(.5, 1.25, 2), "far": trap(1.3, 2, 3, 3)},
              "Heading": {"small": trap(0, 0, 10, 35), "large": trap(15, 45, 90, 90)}}
    y = np.linspace(0, .5, 501)
    out = {"slow": np.clip(np.minimum(1, (.2 - y) / .15), 0, 1), "medium": tri_arr(y, .1, .25, .4),
           "fast": np.clip(np.minimum(1, (y - .3) / .15), 0, 1)}
    rules = [{"if": [("Distance", "far"), ("Heading", "small")], "then": "fast"},
             {"if": [("Distance", "medium"), ("Heading", "small")], "then": "medium"},
             {"if": [("Distance", "near"), ("Heading", "large")], "op": "or", "then": "slow"}]
    v, _, w = mamdani({"Distance": 1.6, "Heading": 20}, inputs, rules, y, out, defuzz="com",
                      output_peaks={"slow": .05, "medium": .25, "fast": .45})
    assert np.allclose(w, [0.3 / 0.7, 0.4 / 0.75, 5 / 30], atol=1e-6)
    assert np.isclose(v, 0.2964, atol=2e-3)
    vc, _, _ = mamdani({"Distance": 1.6, "Heading": 20}, inputs, rules, y, out, defuzz="centroid")
    assert 0.27 < vc < 0.30
