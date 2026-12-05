# Thin-film interference in a soap film

**Area:** Waves and optics · **Level:** First-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

A soap film ($n = 1.33$) is surrounded by air and viewed in reflected light at normal incidence. What is the smallest non-zero film thickness that gives a bright (constructive) reflection for light of vacuum wavelength 600 nm?

## 2. Reference solution

Count the phase shifts on reflection. At the top surface (air to film, $n$ increases) the reflected wave gains a half-wave shift. At the bottom surface (film to air, $n$ decreases) there is none. So the two reflected waves already differ by $\lambda/2$, and the condition for constructive interference is

$$2nt = \left(m + \tfrac12\right)\lambda, \qquad m = 0, 1, 2, \dots$$

The smallest thickness has $m = 0$:

$$t = \frac{\lambda}{4n} = \frac{600\ \text{nm}}{4(1.33)} = 113\ \text{nm}$$

**Check.** A film much thinner than this looks dark in reflection, because the half-wave shift then makes the two reflections cancel. That matches the black appearance of a soap film just before it bursts.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | Identifies one half-wave phase shift (top surface only) | 3 |
| 2 | Uses the optical path 2nt (wavelength in the film) | 2 |
| 3 | Correct condition 2nt = (m + ½)λ for constructive reflection | 2 |
| 4 | t = λ/(4n) ≈ 113 nm with units | 2 |
| 5 | Physical check (thin-film limit is dark, or similar) | 1 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

For constructive interference the extra path must be a whole number of wavelengths in the film:

$$2nt = m\lambda \quad\Rightarrow\quad t_{\min} = \frac{\lambda}{2n} = \frac{600}{2(1.33)} = 226\ \text{nm}$$

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | Identifies one half-wave phase shift (top surface only) | 0 / 3 |
| 2 | Uses the optical path 2nt (wavelength in the film) | 2 / 2 |
| 3 | Correct condition 2nt = (m + ½)λ for constructive reflection | 0 / 2 |
| 4 | t = λ/(4n) ≈ 113 nm with units | 0 / 2 |
| 5 | Physical check (thin-film limit is dark, or similar) | 0 / 1 |

**Score: 2 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `MISSING-PHYSICS` | The half-wave phase shift at the air-to-film reflection is ignored, so the conditions for bright and dark are swapped. |
| `PLAUSIBLE-BUT-WRONG` | 226 nm is in fact a thickness that gives a dark reflection at 600 nm. The answer has the right form and size, so it looks correct. |

**Verdict.** Incorrect. The optical path is right, but without the reflection phase shift the response finds a dark fringe, not a bright one.

**Feedback to the model.** One reflection (air to film) is inverted, so constructive reflection needs 2nt = (m + ½)λ, giving t = λ/(4n) = 113 nm. Always count phase shifts at each surface first.
