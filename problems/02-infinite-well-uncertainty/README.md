# Position uncertainty in the infinite square well

**Area:** Quantum mechanics · **Level:** Second-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

A particle is in the ground state of a one-dimensional infinite square well of width $L$ (walls at $x = 0$ and $x = L$):

$$\psi_1(x) = \sqrt{\tfrac{2}{L}}\,\sin\!\left(\tfrac{\pi x}{L}\right)$$

Find $\langle x\rangle$, $\langle x^2\rangle$ and the position uncertainty $\Delta x$, as multiples of $L$.

## 2. Reference solution

By symmetry of $|\psi_1|^2$ about $x = L/2$, $\langle x\rangle = L/2$.

$$\langle x^2\rangle = \frac{2}{L}\int_0^L x^2\sin^2\!\frac{\pi x}{L}\,dx = L^2\left(\frac13 - \frac{1}{2\pi^2}\right)$$

using $\int_0^L x^2\sin^2(\pi x/L)\,dx = L^3\left(\tfrac16 - \tfrac{1}{4\pi^2}\right)$. Then

$$\Delta x = \sqrt{\langle x^2\rangle - \langle x\rangle^2} = L\sqrt{\frac{1}{12} - \frac{1}{2\pi^2}} = 0.181\,L$$

**Checks.** $\Delta x$ is smaller than the classical value $L/\sqrt{12} = 0.289\,L$ for a particle spread uniformly, because the ground state is concentrated near the centre. For large $n$ the term $1/(2n^2\pi^2)$ vanishes and $\Delta x \to L/\sqrt{12}$: the classical limit.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | States or derives ⟨x⟩ = L/2 (symmetry or integral) | 1 |
| 2 | Sets up ⟨x²⟩ as the correct normalised integral | 2 |
| 3 | Evaluates ⟨x²⟩ = L²(1/3 − 1/(2π²)) correctly | 3 |
| 4 | Δx = L√(1/12 − 1/(2π²)) ≈ 0.181 L | 2 |
| 5 | Physical check: comparison with the classical L/√12 or the large-n limit | 2 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

For a particle confined to $[0, L]$ the probability is spread across the box, so

$$\langle x\rangle = \frac{L}{2}, \qquad \langle x^2\rangle = \frac{1}{L}\int_0^L x^2\,dx = \frac{L^2}{3}$$

$$\Delta x = \sqrt{\frac{L^2}{3} - \frac{L^2}{4}} = \frac{L}{\sqrt{12}} \approx 0.289\,L$$

This is the standard result for a particle in a box.

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | States or derives ⟨x⟩ = L/2 (symmetry or integral) | 1 / 1 |
| 2 | Sets up ⟨x²⟩ as the correct normalised integral | 0 / 2 |
| 3 | Evaluates ⟨x²⟩ = L²(1/3 − 1/(2π²)) correctly | 0 / 3 |
| 4 | Δx = L√(1/12 − 1/(2π²)) ≈ 0.181 L | 0 / 2 |
| 5 | Physical check: comparison with the classical L/√12 or the large-n limit | 0 / 2 |

**Score: 1 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `CONCEPT` | The response averages with a uniform density 1/L instead of |ψ₁|² = (2/L) sin²(πx/L). That is the classical distribution, not the quantum ground state. |
| `PLAUSIBLE-BUT-WRONG` | L/√12 is a familiar number and the working is tidy, so the answer looks right. It is the classical limit, reached only for large n. |
| `FALSE-CONFIDENCE` | Calling it 'the standard result for a particle in a box' asserts authority without justification. |

**Verdict.** Incorrect. Only ⟨x⟩ is right. The response replaces the wavefunction with a uniform distribution, giving the classical answer.

**Feedback to the model.** Weight the integral with |ψ₁|²: ⟨x²⟩ = L²(1/3 − 1/(2π²)), so Δx ≈ 0.181 L. Your L/√12 is what Δx approaches for highly excited states.
