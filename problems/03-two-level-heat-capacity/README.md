# Heat capacity of a two-level system

**Area:** Statistical mechanics · **Level:** Third-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

$N$ independent particles each have two energy levels, $0$ and $\varepsilon$ (both non-degenerate), and are in equilibrium at temperature $T$.

(a) Find the heat capacity $C(T)$.
(b) Describe its behaviour as $T \to 0$ and $T \to \infty$.
(c) Find the temperature of the maximum and the maximum value, numerically.

## 2. Reference solution

The single-particle partition function is $Z = 1 + e^{-\beta\varepsilon}$, so the mean energy per particle is

$$\bar E = \frac{\varepsilon}{e^{\beta\varepsilon} + 1}$$

With $x = \varepsilon/k_BT$,

$$\frac{C}{Nk_B} = \frac{x^2 e^{x}}{(1+e^{x})^2}$$

(b) As $T\to0$ ($x\to\infty$), $C \approx Nk_B x^2 e^{-x} \to 0$ exponentially: the gap freezes out excitations. As $T\to\infty$ ($x\to0$), $C \approx Nk_B x^2/4 \to 0$: both levels become equally populated and the energy saturates at $N\varepsilon/2$, so it can no longer rise.

(c) Setting $dC/dx = 0$ gives $x\tanh(x/2) = 2$, so $x = 2.40$:

$$k_BT_{\max} = 0.417\,\varepsilon, \qquad C_{\max} = 0.439\,Nk_B$$

This peak is the Schottky anomaly.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | Correct partition function and mean energy | 2 |
| 2 | Correct C/(N k) = x² eˣ/(1+eˣ)² | 2 |
| 3 | Low-temperature limit: exponential decay to zero | 1 |
| 4 | High-temperature limit: C → 0, with the saturation reason | 2 |
| 5 | Peak at k T ≈ 0.417 ε (equation x tanh(x/2) = 2 or numerical) | 2 |
| 6 | Peak value ≈ 0.44 N k | 1 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

$Z = 1 + e^{-\varepsilon/kT}$, so $\bar E = \varepsilon/(e^{\varepsilon/kT}+1)$ and

$$C = Nk\left(\frac{\varepsilon}{kT}\right)^2\frac{e^{\varepsilon/kT}}{(1+e^{\varepsilon/kT})^2}$$

At low $T$, $C \to 0$. At high $T$, by equipartition, $C \to Nk/2$.

The maximum occurs when the thermal energy matches the gap, $kT = \varepsilon$, where $C = Nk\,e/(1+e)^2 = 0.197\,Nk$.

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | Correct partition function and mean energy | 2 / 2 |
| 2 | Correct C/(N k) = x² eˣ/(1+eˣ)² | 2 / 2 |
| 3 | Low-temperature limit: exponential decay to zero | 1 / 1 |
| 4 | High-temperature limit: C → 0, with the saturation reason | 0 / 2 |
| 5 | Peak at k T ≈ 0.417 ε (equation x tanh(x/2) = 2 or numerical) | 0 / 2 |
| 6 | Peak value ≈ 0.44 N k | 0 / 1 |

**Score: 5 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `CONCEPT` | Equipartition does not apply: a two-level system has a bounded spectrum, so C → 0 at high T. The response's own formula gives C → 0 as x → 0, which contradicts its stated limit. |
| `HEURISTIC-AS-RESULT` | 'kT = ε' is a rough guess presented as the location of the maximum. The derivative condition gives kT = 0.417 ε. |
| `INTERNAL-INCONSISTENCY` | C(kT = ε) = 0.197 Nk is lower than C at kT = 0.417 ε (0.439 Nk), so the claimed point is not a maximum. A quick evaluation would expose this. |

**Verdict.** Partially correct (5/10). The derivation of C(T) is right; the limits and the peak are wrong, and they contradict the response's own formula.

**Feedback to the model.** Check claimed limits against your own expression: as x → 0, x²eˣ/(1+eˣ)² → x²/4 → 0. Solve dC/dx = 0 (x tanh(x/2) = 2) for the peak: kT ≈ 0.417 ε, C ≈ 0.44 Nk.
