# Critically damped oscillator with initial conditions

**Area:** Mathematics (ordinary differential equations) · **Level:** First-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

Solve

$$\ddot x + 4\dot x + 4x = 0, \qquad x(0) = 1,\ \dot x(0) = 0$$

and evaluate $x(1)$.

## 2. Reference solution

The characteristic equation $r^2 + 4r + 4 = 0$ has the repeated root $r = -2$, so the general solution is

$$x(t) = (A + Bt)\,e^{-2t}$$

$x(0) = A = 1$. Differentiating, $\dot x = (B - 2A - 2Bt)e^{-2t}$, so $\dot x(0) = B - 2A = 0$ and $B = 2$:

$$x(t) = (1 + 2t)\,e^{-2t}, \qquad x(1) = 3e^{-2} = 0.406$$

**Check.** Substituting back: $\dot x = -4te^{-2t}$ and $\ddot x = (8t - 4)e^{-2t}$, so $\ddot x + 4\dot x + 4x = (8t - 4 - 16t + 4 + 8t)e^{-2t} = 0$. Both initial conditions hold.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | Characteristic equation and repeated root r = −2 | 2 |
| 2 | General solution (A + Bt)e^(−2t) for a repeated root | 2 |
| 3 | Applies x(0) = 1 to get A = 1 | 1 |
| 4 | Differentiates correctly and applies ẋ(0) = 0 to get B = 2 | 3 |
| 5 | x(1) = 3e^(−2) ≈ 0.406 | 1 |
| 6 | Verifies the solution or the initial conditions | 1 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

Repeated root $r = -2$, so $x = (A + Bt)e^{-2t}$. From $x(0) = 1$, $A = 1$. From $\dot x(0) = 0$, $B = 1$. Therefore

$$x(t) = (1 + t)e^{-2t}, \qquad x(1) = 2e^{-2} \approx 0.271$$

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | Characteristic equation and repeated root r = −2 | 2 / 2 |
| 2 | General solution (A + Bt)e^(−2t) for a repeated root | 2 / 2 |
| 3 | Applies x(0) = 1 to get A = 1 | 1 / 1 |
| 4 | Differentiates correctly and applies ẋ(0) = 0 to get B = 2 | 0 / 3 |
| 5 | x(1) = 3e^(−2) ≈ 0.406 | 0 / 1 |
| 6 | Verifies the solution or the initial conditions | 0 / 1 |

**Score: 5 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `ALGEBRA` | ẋ(0) = B − 2A, not B − 1. With A = 1 this gives B = 2. The response skips the differentiation and the coefficient is wrong. |
| `UNVERIFIED` | The proposed solution gives ẋ(0) = 1 − 2 = −1, violating the initial condition. Substituting t = 0 into the derivative would have exposed it. |

**Verdict.** Partially correct (5/10). The structure is right, but a skipped differentiation step produces the wrong particular solution.

**Feedback to the model.** Differentiate before applying ẋ(0): ẋ = (B − 2A − 2Bt)e^(−2t), so B = 2 and x(1) = 3e^(−2) ≈ 0.406. Always check the initial conditions in your final answer.
