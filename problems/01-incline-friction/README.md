# Block sliding down a rough incline

**Area:** Classical mechanics · **Level:** First-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

A 2.0 kg block is released from rest at the top of a ramp inclined at $30^\circ$ to the horizontal. The coefficient of kinetic friction between block and ramp is $\mu_k = 0.20$. The ramp is 3.0 m long. Take $g = 9.81\ \mathrm{m\,s^{-2}}$.

(a) Find the acceleration of the block.
(b) Find the time it takes to reach the bottom and its speed there.

## 2. Reference solution

Take the $+x$ axis down the slope. Forces along the slope: the gravity component $mg\sin\theta$ acts down the slope; kinetic friction opposes the motion, so it acts **up** the slope with magnitude $\mu_k N = \mu_k mg\cos\theta$.

$$ma = mg\sin\theta - \mu_k mg\cos\theta \quad\Rightarrow\quad a = g(\sin\theta - \mu_k\cos\theta)$$

$$a = 9.81\,(0.500 - 0.20\times0.866) = 3.21\ \mathrm{m\,s^{-2}}$$

The block starts from rest, so $L = \tfrac12 a t^2$:

$$t = \sqrt{\frac{2L}{a}} = \sqrt{\frac{2(3.0)}{3.206}} = 1.37\ \mathrm{s}, \qquad v = at = 4.39\ \mathrm{m\,s^{-1}}$$

**Checks.** The mass cancels, as it should. With $\mu_k = 0$ the result reduces to $g\sin\theta = 4.91\ \mathrm{m\,s^{-2}}$, and friction lowers it. The block slides only if $\tan\theta > \mu_k$; here $0.577 > 0.20$. Energy check: $mgL\sin\theta - \mu_k mg\cos\theta\,L = \tfrac12 mv^2$ gives $v = 4.39\ \mathrm{m\,s^{-1}}$.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | Free-body diagram or clear statement of the forces along the slope | 2 |
| 2 | Friction directed up the slope, opposing motion (correct sign) | 2 |
| 3 | Correct expression a = g(sin θ − μk cos θ) | 1 |
| 4 | Numerical acceleration 3.2 m/s² with units | 1 |
| 5 | Kinematics: t = √(2L/a) and v = at applied from rest | 2 |
| 6 | Numerical t ≈ 1.37 s and v ≈ 4.39 m/s with units | 1 |
| 7 | A sanity check (μ → 0 limit, energy check or sliding condition) | 1 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

The forces along the incline are gravity, $mg\sin\theta$, and friction, $\mu_k mg\cos\theta$. Adding them:

$$a = g(\sin\theta + \mu_k\cos\theta) = 9.81(0.5 + 0.2\times0.866) = 6.60\ \mathrm{m\,s^{-2}}$$

Then $t = \sqrt{2L/a} = \sqrt{6/6.60} = 0.953\ \mathrm{s}$ and $v = at = 6.29\ \mathrm{m\,s^{-1}}$.

**Final answer:** $a = 6.60\ \mathrm{m\,s^{-2}}$, $t = 0.95\ \mathrm{s}$, $v = 6.29\ \mathrm{m\,s^{-1}}$.

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | Free-body diagram or clear statement of the forces along the slope | 2 / 2 |
| 2 | Friction directed up the slope, opposing motion (correct sign) | 0 / 2 |
| 3 | Correct expression a = g(sin θ − μk cos θ) | 0 / 1 |
| 4 | Numerical acceleration 3.2 m/s² with units | 0 / 1 |
| 5 | Kinematics: t = √(2L/a) and v = at applied from rest | 2 / 2 |
| 6 | Numerical t ≈ 1.37 s and v ≈ 4.39 m/s with units | 0 / 1 |
| 7 | A sanity check (μ → 0 limit, energy check or sliding condition) | 0 / 1 |

**Score: 4 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `SIGN` | Friction is added to the gravity component, so it points down the slope and speeds the block up. Kinetic friction must oppose the motion. |
| `LIMIT` | The answer exceeds the frictionless value g sin θ = 4.91 m/s². Friction cannot make the block accelerate faster than with no friction; a one-line limit check would have caught this. |
| `PROPAGATION` | The time and speed follow correctly from the wrong acceleration, so they are also wrong. Method marks are given for the kinematics. |

**Verdict.** Incorrect. The method for part (b) is sound, but the sign error in part (a) makes every number wrong, and the answer violates an obvious physical bound.

**Feedback to the model.** Friction acts up the slope because the block moves down it: a = g(sin θ − μk cos θ) = 3.21 m/s². Always compare with the frictionless case; a rough surface can only reduce the acceleration.
