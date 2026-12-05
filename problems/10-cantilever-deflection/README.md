# Tip deflection of a loaded cantilever

**Area:** Mechanical engineering · **Level:** Second-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

A steel cantilever ($E = 200$ GPa) is 1.0 m long with a solid rectangular cross-section 20 mm wide and 40 mm deep. The 40 mm side is vertical. A vertical load of 500 N acts at the free end. Neglect self-weight. Find the tip deflection.

## 2. Reference solution

Bending is about the horizontal axis, so the depth in the load direction is $h = 40$ mm and the width is $b = 20$ mm:

$$I = \frac{bh^3}{12} = \frac{(0.020)(0.040)^3}{12} = 1.067\times10^{-7}\ \mathrm{m^4}$$

For a tip load on a cantilever,

$$\delta = \frac{PL^3}{3EI} = \frac{500\times1.0^3}{3(200\times10^9)(1.067\times10^{-7})} = 7.81\times10^{-3}\ \mathrm{m} = 7.81\ \mathrm{mm}$$

**Check.** Turning the section on its side ($I = hb^3/12$) makes it four times less stiff ($31.3$ mm), which is why beams are loaded on their deep side. Also, $\delta/L \approx 1/128$: a plausible elastic deflection.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | Correct beam formula δ = PL³/(3EI) for a tip load | 2 |
| 2 | Identifies the bending axis: depth h = 40 mm in the load direction | 3 |
| 3 | I = bh³/12 ≈ 1.07 × 10⁻⁷ m⁴ | 2 |
| 4 | δ ≈ 7.81 mm with consistent SI units | 2 |
| 5 | Reasonableness check (δ/L or stiffness comparison) | 1 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

Second moment of area: $I = \frac{bh^3}{12}$ with $b = 40$ mm and $h = 20$ mm, so

$$I = \frac{0.040\times0.020^3}{12} = 2.67\times10^{-8}\ \mathrm{m^4}$$

$$\delta = \frac{PL^3}{3EI} = \frac{500}{3(200\times10^9)(2.67\times10^{-8})} = 0.0313\ \mathrm{m} = 31.3\ \mathrm{mm}$$

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | Correct beam formula δ = PL³/(3EI) for a tip load | 2 / 2 |
| 2 | Identifies the bending axis: depth h = 40 mm in the load direction | 0 / 3 |
| 3 | I = bh³/12 ≈ 1.07 × 10⁻⁷ m⁴ | 0 / 2 |
| 4 | δ ≈ 7.81 mm with consistent SI units | 0 / 2 |
| 5 | Reasonableness check (δ/L or stiffness comparison) | 0 / 1 |

**Score: 2 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `GEOMETRY` | Width and depth are swapped: the 40 mm side is vertical, in the load direction, so it must be cubed. The response bends the beam about its weak axis. |
| `PROPAGATION` | I is four times too small, so the deflection is four times too large. |
| `PLAUSIBLE-BUT-WRONG` | The formula and units are correct and the number is reasonable for a beam, so the error is easy to miss without checking the orientation. |

**Verdict.** Incorrect. The right formula is applied to the wrong bending axis, giving 31.3 mm instead of 7.81 mm.

**Feedback to the model.** Cube the dimension that lies in the load direction: I = (0.020)(0.040)³/12 = 1.07 × 10⁻⁷ m⁴, so δ = 7.81 mm. Sketch the section with the load arrow before computing I.
