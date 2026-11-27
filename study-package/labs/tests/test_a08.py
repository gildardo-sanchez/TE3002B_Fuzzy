import numpy as np
from a08_tuning import simulate, metrics, p_controller, fuzzy_controller


def test_p_control_steady_state_error():
    t, p, u = simulate(p_controller(0.8))
    m = metrics(t, p, 10.0)
    assert np.isclose(m["ess"], 10 * 12 / (12 + 24), atol=0.02)
    assert 0.5 < m["overshoot"] < 1.5          # measured above the FINAL value (cm)


def test_metrics_on_known_signal():
    t = np.linspace(0, 5, 501)
    p = 1 - np.exp(-2 * t) * np.cos(4 * t)           # underdamped step to 1
    m = metrics(t, p, 1.0, p0=0.0)
    assert np.isclose(m["overshoot"], p.max() - p[-1], atol=1e-9)
    assert 1.0 < m["settling_time"] < 2.5


def test_fuzzy_controller_curve():
    f = fuzzy_controller(zero_halfwidth=5, n_terms=5)
    assert np.isclose(f(0.0), 0.0, atol=1e-6)
    assert np.isclose(f(7.0), -f(-7.0), atol=1e-6)        # odd symmetry
    assert f(20) > 7.5                                     # centroid of PB ~ 8.2 V
    narrow, wide = fuzzy_controller(2), fuzzy_controller(8)
    assert narrow(1.0) > wide(1.0)                         # narrower zero zone -> higher local gain
