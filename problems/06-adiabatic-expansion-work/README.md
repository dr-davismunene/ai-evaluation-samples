# Work in a reversible adiabatic expansion

**Area:** Thermodynamics · **Level:** First-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

One mole of a monatomic ideal gas at 300 K expands reversibly and adiabatically until its volume has doubled. Find the final temperature and the work done by the gas. Use $R = 8.314\ \mathrm{J\,mol^{-1}\,K^{-1}}$.

## 2. Reference solution

For a reversible adiabatic process $TV^{\gamma-1}$ is constant, with $\gamma = 5/3$ for a monatomic gas:

$$T_2 = T_1\left(\frac{V_1}{V_2}\right)^{\gamma-1} = 300\times2^{-2/3} = 189\ \mathrm{K}$$

With $Q = 0$, the first law gives $W_{\text{by}} = -\Delta U = nC_V(T_1 - T_2)$, with $C_V = \tfrac32R$:

$$W_{\text{by}} = 1\times\tfrac32(8.314)(300 - 189.0) = 1.38\times10^3\ \mathrm{J}$$

**Check.** The work is less than the isothermal value $nRT_1\ln2 = 1.73\times10^3$ J for the same doubling, because the gas cools and its pressure drops faster along an adiabat.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | Uses TV^(γ−1) = constant with γ = 5/3 | 2 |
| 2 | T₂ ≈ 189 K | 2 |
| 3 | First law with Q = 0: W_by = nC_V(T₁ − T₂) | 3 |
| 4 | W ≈ 1.38 × 10³ J with correct sign convention stated | 2 |
| 5 | Check against the isothermal case or a limit | 1 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

For an ideal gas expansion, $W = nRT\ln(V_2/V_1)$:

$$W = (1)(8.314)(300)\ln 2 = 1.73\times10^3\ \mathrm{J}$$

Since the process is adiabatic, the temperature stays at 300 K.

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | Uses TV^(γ−1) = constant with γ = 5/3 | 0 / 2 |
| 2 | T₂ ≈ 189 K | 0 / 2 |
| 3 | First law with Q = 0: W_by = nC_V(T₁ − T₂) | 0 / 3 |
| 4 | W ≈ 1.38 × 10³ J with correct sign convention stated | 0 / 2 |
| 5 | Check against the isothermal case or a limit | 0 / 1 |

**Score: 0 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `WRONG-MODEL` | nRT ln(V₂/V₁) is the work for an isothermal process. An adiabatic process is a different path. |
| `CONCEPT` | 'Adiabatic' means no heat exchange, not constant temperature. In an adiabatic expansion the gas does work from its internal energy and cools. |

**Verdict.** Incorrect. The response confuses adiabatic with isothermal; both the temperature and the work are wrong.

**Feedback to the model.** Adiabatic means Q = 0. Use TV^(γ−1) = const to get T₂ = 189 K, then W = nC_V(T₁ − T₂) = 1.38 kJ, which is less than the isothermal 1.73 kJ.
