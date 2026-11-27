---
title: Fuzzy relations and IF–THEN rules
kind: prereading
session: 4
week: 2
decks: 05-fuzzy-relations-rules
time: 20 min
---

# Pre-reading 4 · Fuzzy relations and IF–THEN rules

> **Read before Session 4.** ≈ 20 minutes.

## Why this matters for a roboticist

A rule like "IF the obstacle is close THEN brake hard" links two different variables (distance and brake command). Mathematically, a rule is a **fuzzy relation** between two universes. Understanding relations is what lets us compute what a rule concludes for an input that only partially matches it.

## Key ideas

**Fuzzy relation.** A fuzzy relation $R$ between $X$ and $Y$ is a fuzzy set on the Cartesian product:

$$ R : X \times Y \to [0,1], \qquad \mu_R(x,y) = \text{strength of the relation between } x \text{ and } y. $$

On finite universes it is just a **matrix** with entries in [0, 1]. Example — "approximately equal" on $U=\{1,2,3\}$:

$$ R = \begin{bmatrix} 1 & 0.8 & 0.3 \\ 0.8 & 1 & 0.8 \\ 0.3 & 0.8 & 1 \end{bmatrix} $$

It is **reflexive** ($R(u,u)=1$) and **symmetric** ($R = R^\top$), as expected from "approximately equal".

**Operations** are element-wise: $(R\cup S)(x,y) = \max(R, S)$, $(R\cap S)(x,y)=\min(R,S)$, $\overline{R} = 1-R$. **Projections** collapse one variable with max: $\text{proj}_X R(x) = \max_y R(x,y)$.

**Fuzzy rules.** The basic form is

> IF $x$ is $A$ THEN $y$ is $B$

where "$x$ is $A$" is the **antecedent** (premise) and "$y$ is $B$" the **consequent**; $A$ and $B$ are linguistic values (fuzzy sets). Antecedents can combine several conditions with AND/OR; consequents can set several outputs ("left wheel fast AND right wheel slow").

**Processing a rule** (preview of Sessions 5–7): (1) read the antecedent, (2) fuzzify the inputs, (3) combine them with fuzzy operators → **firing strength** $w$, (4) apply $w$ to the consequent (**implication**, e.g. clip at $w$), (5) obtain a fuzzy output set, (6) defuzzify.

**Approximate reasoning.** Classical *modus ponens*: from "A" and "A → B" conclude "B". The **generalized modus ponens** allows a fact $A'$ that is only *close* to $A$:

> Fact: $x$ is $A'$  ·  Rule: IF $x$ is $A$ THEN $y$ is $B$  ⟹  Conclusion: $y$ is $B'$ (close to $B$).

## Worked mini-example

Two experts rate how *safe* each action is given which sonar detects an obstacle (rows: left, front, right; columns: turn left, straight, turn right):

$$ R = \begin{bmatrix} 0.1 & 0.6 & 0.9 \\ 0.5 & 0 & 0.5 \\ 0.9 & 0.6 & 0.1 \end{bmatrix}, \quad S = \begin{bmatrix} 0.3 & 0.4 & 1 \\ 0.6 & 0.1 & 0.4 \\ 0.8 & 0.7 & 0.2 \end{bmatrix}. $$

"Safe according to *both*" (conservative) is $R\cap S$; for an obstacle in front: $\min$ row-wise $= [0.5, 0, 0.4]$ → turning left is the best agreed option.

## Check yourself

1. Compute row "left" of $R \cup S$.
2. Is $R$ symmetric? Reflexive?
3. In "IF the floor is slippery AND speed is high THEN acceleration is gentle", identify antecedent(s), consequent and the operator that combines the antecedents.

<details><summary>Answers</summary>

1. $[0.3, 0.6, 1.0]$.
2. Not symmetric ($R_{12}=0.6 \ne R_{21}=0.5$) and not reflexive (diagonal is not all 1). It is not even square in meaning: rows and columns are different universes.
3. Antecedents: "floor is slippery", "speed is high"; consequent: "acceleration is gentle"; combined with AND (a T-norm, usually min).

</details>

## Go deeper (optional)

- **[R] ch. 3** — classical and fuzzy relations, properties, many exercises.
- **[KY] ch. 5** — fuzzy relations (formal).
- **[JSM] ch. 3** — fuzzy rules and fuzzy reasoning, with the graphical method used in class.
- **[Mendel95]** — tutorial view of rules and inference for engineers.
