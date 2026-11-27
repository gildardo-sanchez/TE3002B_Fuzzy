"""A09 — First-order Sugeno model trained with ANFIS hybrid learning (STARTER).

Task: learn the calibration curve distance(voltage) of an IR range sensor (data/ir_calibration.csv).
Rule i:  IF V is A_i (Gaussian, centre c_i, width s_i)  THEN  d_i = p_i * V + r_i
Run:  pytest tests/test_a09.py -v
"""
import numpy as np


class Sugeno1D:
    def __init__(self, n_rules=3, x_range=(0.4, 3.0), sigma=None):
        lo, hi = x_range
        self.c = np.linspace(lo + 0.15 * (hi - lo), hi - 0.15 * (hi - lo), n_rules)   # premise: centres
        self.s = np.full(n_rules, sigma if sigma else (hi - lo) / (2.5 * n_rules))      # premise: widths
        self.p = np.zeros(n_rules)                                                       # consequent slopes
        self.r = np.zeros(n_rules)                                                       # consequent offsets

    def firing(self, x):
        """Layers 1-3: normalised firing strengths, shape (len(x), n_rules); each row sums to 1."""
        raise NotImplementedError  # TODO

    def predict(self, x):
        """Layers 4-5: sum_i wbar_i (p_i x + r_i)."""
        raise NotImplementedError  # TODO

    def fit_lse(self, x, y, ridge=1e-8):
        """Forward pass of the hybrid rule: premises fixed -> the output is LINEAR in (p, r).
        Build A = [wbar_1 x ... wbar_n x | wbar_1 ... wbar_n] and solve the (ridge) least-squares problem."""
        raise NotImplementedError  # TODO

    def mse(self, x, y):
        """Mean squared error of predict(x) vs y."""
        raise NotImplementedError  # TODO

    def train(self, x, y, epochs=100, lr=0.05):
        """Hybrid learning: every epoch, a gradient step on the premise parameters (c, s) followed by fit_lse.
        A numerical gradient is fine. Tip: if an epoch makes the error worse, undo it and halve lr.
        Return the list of training MSE per epoch."""
        raise NotImplementedError  # TODO
