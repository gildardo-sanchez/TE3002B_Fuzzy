---
title: Fuzzy set operations — AND, OR, NOT in degrees
kind: prereading
session: 2
week: 1
decks: 03-fuzzy-set-operations
time: 15 min
---

# Pre-reading 2 · Fuzzy set operations — AND, OR, NOT in degrees

> **Read before Session 2.** ≈ 15 minutes.

## Why this matters for a roboticist

Every rule of a controller combines conditions: "IF the obstacle is close **AND** the robot is fast…", "IF the left **OR** the front sonar detects something…". In crisp logic the answer is 0 or 1. In fuzzy logic we need operators that combine *degrees* and still behave like AND/OR/NOT when the degrees are 0 or 1.

## Key ideas

Let $A$ and $B$ be fuzzy sets on the same universe $X$.

**Zadeh's standard operators**

$$ \mu_{A\cup B}(x) = \max\big(\mu_A(x), \mu_B(x)\big), \qquad \mu_{A\cap B}(x) = \min\big(\mu_A(x), \mu_B(x)\big), \qquad \mu_{\overline{A}}(x) = 1 - \mu_A(x). $$

- Union (OR) is the **upper envelope** of the two curves; intersection (AND) is the **lower envelope**.
- When $\mu \in \{0,1\}$ they reduce *exactly* to Boolean OR, AND, NOT.

**T-norms and S-norms.** min is not the only valid AND. Any function $T(a,b)$ that is commutative, associative, monotone and satisfies $T(a,1)=a$ is a **T-norm** (a fuzzy AND); its dual $S(a,b) = 1 - T(1-a, 1-b)$ is an **S-norm** (a fuzzy OR).

| Name | AND $T(a,b)$ | OR $S(a,b)$ |
|---|---|---|
| Zadeh | $\min(a,b)$ | $\max(a,b)$ |
| Algebraic | $a\cdot b$ | $a + b - ab$ |
| Bounded (Łukasiewicz) | $\max(0, a+b-1)$ | $\min(1, a+b)$ |
| Drastic | $b$ if $a=1$, $a$ if $b=1$, else 0 | $b$ if $a=0$, $a$ if $b=0$, else 1 |

For any $a, b$: drastic ≤ bounded ≤ product ≤ min. The min is the *largest* T-norm. The product gives smoother control surfaces and is the standard AND in neuro-fuzzy systems.

**Laws that break.** With min/max/1−μ, commutativity, associativity, distributivity, idempotence, involution and De Morgan's laws still hold. But the **law of excluded middle** ($A \cup \overline{A} = X$) and the **law of contradiction** ($A \cap \overline{A} = \emptyset$) do **not**: if $\mu_A(x)=0.5$, then $\mu_{A\cap\overline{A}}(x) = 0.5$. This is not a bug — an obstacle at 1 m really is somewhat "close" and somewhat "not close".

## Worked mini-example

A robot moves at a speed that is *fast* to degree 0.7, and an obstacle is *close* to degree 0.4.

- fast AND close: min = 0.4, product = 0.28, bounded = 0.1
- fast OR close: max = 0.7, algebraic sum = 0.82, bounded = 1.0
- NOT close: 0.6

```python
import numpy as np
a, b = 0.7, 0.4
print(min(a, b), a * b, max(0, a + b - 1))    # 0.4 0.28 0.1
print(max(a, b), a + b - a * b, min(1, a + b))  # 0.7 0.82 1.0
```

## Check yourself

1. Which T-norm is the largest? Which is the smallest?
2. Verify De Morgan with the algebraic pair for $a=0.7$, $b=0.4$: is $1 - S(a,b) = T(1-a, 1-b)$?
3. For which value of $\mu_A(x)$ is $\mu_{A\cap\overline{A}}(x)$ maximal, and what is that maximum?

<details><summary>Answers</summary>

1. Largest: min. Smallest: the drastic product.
2. $1 - 0.82 = 0.18$ and $(0.3)(0.6) = 0.18$. ✓
3. At $\mu_A = 0.5$; the maximum is 0.5.

</details>

## Go deeper (optional)

- **[KY] ch. 3** — operations on fuzzy sets, axioms of t-norms and t-conorms.
- **[R] ch. 2** — fuzzy set operations and their properties with examples.
- **[JSM] ch. 2** — compact presentation with figures of each operator.
- scikit-fuzzy: `fuzz.fuzzy_and`, `fuzz.fuzzy_or`, `fuzz.fuzzy_not` in the [documentation](https://pythonhosted.org/scikit-fuzzy/).
