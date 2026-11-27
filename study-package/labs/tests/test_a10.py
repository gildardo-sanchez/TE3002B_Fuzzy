import pytest
from a10_conveyor import controller
from belt_sim import simulate, performance

CASES = [(0.6, -0.1), (-0.6, 0.5), (0.0, -0.6), (0.0, 0.6), (0.6, -0.6)]


@pytest.mark.parametrize("target,x0", CASES)
def test_reaches_target(target, x0):
    perf = performance(simulate(controller, target, x0=x0), target)
    assert not perf["dropped"], "the ball fell off the belt"
    assert perf["overshoot"] <= 0.05, perf
    assert perf["settling_time"] <= 3.0, perf
    assert abs(perf["final_error"]) <= 0.02, perf


def test_output_is_bounded_and_odd():
    for e in [-1.5, -0.3, 0, 0.2, 1.4]:
        for v in [-1, 0, 0.7]:
            u = controller(e, v)
            assert -1.0 <= u <= 1.0
            assert abs(u + controller(-e, -v)) < 1e-6
