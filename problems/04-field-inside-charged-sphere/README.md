# Electric field inside a uniformly charged sphere

**Area:** Electromagnetism · **Level:** First-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

A solid insulating sphere of radius $R = 10.0$ cm carries a charge $Q = 5.0$ nC spread uniformly through its volume. Find the magnitude of the electric field at $r = 5.0$ cm from the centre. Use $k = 1/(4\pi\varepsilon_0) = 8.99\times10^9\ \mathrm{N\,m^2\,C^{-2}}$.

## 2. Reference solution

Apply Gauss's law on a sphere of radius $r < R$. By symmetry $\mathbf E$ is radial and uniform on that surface. The enclosed charge is the fraction of the volume inside:

$$Q_{\text{enc}} = Q\frac{r^3}{R^3}$$

$$E\,4\pi r^2 = \frac{Q_{\text{enc}}}{\varepsilon_0} \quad\Rightarrow\quad E = \frac{kQr}{R^3}$$

$$E = \frac{(8.99\times10^9)(5.0\times10^{-9})(0.050)}{(0.100)^3} = 2.25\times10^3\ \mathrm{N\,C^{-1}}$$

**Checks.** $E$ grows linearly from zero at the centre, as symmetry requires, and at $r = R$ it matches the outside value $kQ/R^2 = 4.49\times10^3$ N/C. At $r = R/2$ it should be half of that, which it is.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | Gauss's law with a spherical surface and symmetry argument | 2 |
| 2 | Enclosed charge Q r³/R³ (only charge inside r) | 3 |
| 3 | E = kQr/R³ | 2 |
| 4 | Numerical value 2.25 × 10³ N/C with units | 2 |
| 5 | Check: continuity at r = R or E = 0 at the centre | 1 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

Using Coulomb's law for a sphere, the field behaves like that of a point charge at the centre:

$$E = \frac{kQ}{r^2} = \frac{(8.99\times10^9)(5.0\times10^{-9})}{(0.050)^2} = 1.80\times10^4\ \mathrm{N/C}$$

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | Gauss's law with a spherical surface and symmetry argument | 0 / 2 |
| 2 | Enclosed charge Q r³/R³ (only charge inside r) | 0 / 3 |
| 3 | E = kQr/R³ | 0 / 2 |
| 4 | Numerical value 2.25 × 10³ N/C with units | 0 / 2 |
| 5 | Check: continuity at r = R or E = 0 at the centre | 0 / 1 |

**Score: 0 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `CONCEPT` | The point-charge result holds only outside the sphere. Inside, only the charge within radius r contributes; the shell outside r gives zero net field. |
| `LIMIT` | The answer is four times the field at the surface (kQ/R² = 4.49 × 10³ N/C) and would diverge at the centre, which is impossible for a smooth charge distribution. |
| `MISSING-JUSTIFICATION` | No Gauss surface or symmetry argument; the formula is asserted. |

**Verdict.** Incorrect. The response applies the exterior formula inside the sphere; the result is 8 times too large.

**Feedback to the model.** Inside a uniform sphere only the enclosed fraction Q r³/R³ counts, giving E = kQr/R³ = 2.25 × 10³ N/C. Check against the surface value: E should rise linearly to kQ/R² at r = R.
