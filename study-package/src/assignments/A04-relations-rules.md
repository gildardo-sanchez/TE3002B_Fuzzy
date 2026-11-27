---
title: Fuzzy relations and rule writing
kind: assignment
session: 4
week: 2
mode: Individual
time: 2 h
code: a04_relations.py
---

# Assignment A04 · Fuzzy relations and rule writing

| Mode | Estimated time | Related session | Code | Submit |
|---|---|---|---|---|
| Individual | 2 h | Session 4 (deck 05) | `labs/a04_relations.py` | Canvas: `.py` file + short PDF report |

## Learning goals

- Build and operate fuzzy relations as matrices.
- Check properties of relations and interpret projections.
- Write a small, well-formed rule base for a robot behaviour.

## Part A — By hand (35 pts)

Two experts rate how **safe** each action is depending on which sonar detects an obstacle (rows: left, front, right sonar; columns: turn left, go straight, turn right):

$$ R = \begin{bmatrix} 0.1 & 0.6 & 0.9 \\ 0.5 & 0 & 0.5 \\ 0.9 & 0.6 & 0.1 \end{bmatrix}, \qquad S = \begin{bmatrix} 0.3 & 0.4 & 1.0 \\ 0.6 & 0.1 & 0.4 \\ 0.8 & 0.7 & 0.2 \end{bmatrix}. $$

1. **(10 pts)** Compute $R \cup S$ and $R \cap S$. Which one would you use on a real robot, and why?
2. **(6 pts)** Compute the projections of $R$ on the sensors and on the actions and interpret them.
3. **(9 pts)** On $U = \{0, 1, 2, 3\}$ build the relation "approximately equal" with $\mu(u,v) = \max(0, 1 - |u - v|/3)$. Write the matrix. Is it reflexive? Symmetric?
4. **(10 pts)** Write a rule base of **at least five rules** for a wall-following robot (inputs: distance to the right wall, front distance; output: turn rate). For each rule identify antecedents, consequent and the operator (AND/OR) used. Check that every combination of inputs fires at least one rule.

## Part B — Python (45 pts)

Complete `labs/a04_relations.py` and check with `pytest tests/test_a04.py -v`. Then:

1. Reproduce your Part A results with your functions.
2. Build the relation "$y$ is much bigger than $x$" on $x, y \in \{0, 0.1, \dots, 3\}$ with $\mu(x,y) = \min(1, \max(0, (y - x)/1.5))$ and show it as a heat-map (`plt.imshow`). Overlay the crisp relation $y > x + 1$ for comparison.

## Part C — Short report (20 pts)

1. What does a row of $R$ with all values low mean for the robot?
2. Discuss one advantage and one risk of combining two experts with $\cup$.

## Rubric

| Criterion | Points |
|---|---|
| Part A — relations and properties | 25 |
| Part A — rule base (well-formed and complete) | 10 |
| Part B — tests | 30 |
| Part B — heat-map | 15 |
| Part C | 20 |
| **Total** | **100** |
