import csv, pathlib
import numpy as np
from a09_anfis import Sugeno1D

rows = list(csv.DictReader(open(pathlib.Path(__file__).resolve().parent.parent / "data" / "ir_calibration.csv")))
V = np.array([float(r["voltage_V"]) for r in rows]); D = np.array([float(r["distance_m"]) for r in rows])
test = np.array([r["is_test"] == "1" for r in rows])


def test_normalized_firing():
    m = Sugeno1D(3)
    wb = m.firing(np.array([0.5, 1.5, 2.9]))
    assert wb.shape == (3, 3) and np.allclose(wb.sum(axis=1), 1.0)


def test_lse_improves_on_zero_model():
    m = Sugeno1D(3)
    before = m.mse(V[~test], D[~test])
    m.fit_lse(V[~test], D[~test])
    assert m.mse(V[~test], D[~test]) < 0.1 * before


def test_hybrid_training_accuracy():
    m = Sugeno1D(3)
    m.fit_lse(V[~test], D[~test]); lse_only = m.mse(V[test], D[test])
    m = Sugeno1D(3)
    m.train(V[~test], D[~test], epochs=100)
    rmse = np.sqrt(m.mse(V[test], D[test]))
    assert rmse < 0.015                                   # better than 1.5 cm on unseen data
    assert m.mse(V[test], D[test]) < lse_only            # premise learning helps
