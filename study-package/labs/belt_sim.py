"""Conveyor-belt simulator used in Assignment A10 (provided — do not modify).

Same model as the in-class widget: the belt motor follows the speed command with a
first-order lag (tau_m) and the ball follows the belt speed with a first-order lag
(tau_b, rolling friction coupling). The belt spans -0.75 m ... 0.75 m.
"""
import numpy as np

BELT_HALF_LENGTH = 0.75


def simulate(controller, target, x0=-0.1, T=4.0, dt=1 / 240, tau_m=0.08, tau_b=0.3, u_max=1.0):
    """Run the closed loop.

    controller(e, v) -> belt speed command (m/s), with e = target - x and v = ball velocity.
    Returns a dict with arrays t, x, v, u and a flag 'dropped' (ball left the belt).
    """
    n = int(round(T / dt))
    t = np.arange(n) * dt
    xs, vs, us = np.zeros(n), np.zeros(n), np.zeros(n)
    x, v, belt = x0, 0.0, 0.0
    dropped = False
    for i in range(n):
        cmd = float(np.clip(controller(target - x, v), -u_max, u_max))
        belt += (cmd - belt) * dt / tau_m
        v += (belt - v) * dt / tau_b
        x += v * dt
        xs[i], vs[i], us[i] = x, v, belt
        if abs(x) > BELT_HALF_LENGTH:
            dropped = True
            xs[i + 1:] = x
            break
    return {"t": t, "x": xs, "v": vs, "u": us, "dropped": dropped}


def performance(run, target, tol=0.02):
    """Overshoot (m), settling time (s, within tol of target until the end) and final error (m)."""
    t, x = run["t"], run["x"]
    x0 = x[0]
    overshoot = max(0.0, (x.max() - target) if target >= x0 else (target - x.min()))
    outside = np.where(np.abs(x - target) > tol)[0]
    if len(outside) == 0:
        ts = 0.0
    elif outside[-1] + 1 < len(t):
        ts = float(t[outside[-1] + 1])
    else:
        ts = float("inf")
    return {"overshoot": float(overshoot), "settling_time": ts, "final_error": float(target - x[-1]),
            "dropped": run["dropped"]}
