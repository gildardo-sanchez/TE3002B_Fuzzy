---
title: ANFIS — calibrate an IR range sensor
kind: assignment
session: 9
week: 5
mode: Individual or pairs
time: 4 h
code: a09_anfis.py
---

# Assignment A09 · ANFIS — calibrate an IR range sensor

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Individual or pairs | 4 h | Session 9 (deck 11) | `labs/a09_anfis.py`, `labs/data/ir_calibration.csv` | Canvas: `.py` + short PDF report |

## Learning goals

- Compute the output of a first-order Sugeno system by hand.
- Implement ANFIS hybrid learning (least squares + gradient descent).
- Interpret a trained neuro-fuzzy model and compare it with a plain regression.

## The data

`data/ir_calibration.csv` has 120 calibration samples of a Sharp-type IR range sensor: output voltage `voltage_V` (0.4–3.0 V), true distance `distance_m`, and a column `is_test` (30 samples reserved for testing — never train on them).

## Part A — By hand (25 pts)

Two rules: R1 IF $V$ is *low* (Gaussian $c = 0.8$, $\sigma = 0.4$) THEN $d_1 = -0.5V + 0.9$; R2 IF $V$ is *high* (Gaussian $c = 2.2$, $\sigma = 0.4$) THEN $d_2 = -0.05V + 0.2$.

1. **(10 pts)** Compute the output at $V = 1.0$ V and at $V = 1.5$ V, showing $w_i$, $\bar w_i$ and $d_i$.
2. **(5 pts)** Write the least-squares problem that finds $(p_1, r_1, p_2, r_2)$ for fixed premises: what are the rows of matrix $A$?
3. **(10 pts)** Count the premise and consequent parameters of a first-order ANFIS with 2 inputs, 3 Gaussian MFs per input and a full grid. How many with 4 inputs? Comment.

## Part B — Python (50 pts)

Complete the `Sugeno1D` class in `labs/a09_anfis.py` and check with `pytest tests/test_a09.py -v` (the hybrid-trained model must reach a test RMSE below 1.5 cm). Then:

1. Plot the training data, the model and the rule consequents before and after training; plot the MFs before and after.
2. Plot training and test RMSE vs epochs. Is there over-fitting?
3. Compare on the **test set**: LSE only (premises fixed), full hybrid training, and a cubic polynomial (`np.polyfit`). Try 2, 3 and 5 rules.

## Part C — Short report (25 pts)

1. Where did the MF centres move during training, and why there? (Look at the curvature of the sensor curve.)
2. Write your trained model as three readable IF–THEN rules.
3. When would you prefer ANFIS over a polynomial or a small neural network for a robot sensor?

## Rubric

| Criterion | Points |
|---|---|
| Part A | 25 |
| Part B — tests | 25 |
| Part B — plots and comparison | 25 |
| Part C | 25 |
| **Total** | **100** |
