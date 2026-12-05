# Cut-off and attenuation of an RC low-pass filter

**Area:** Electrical engineering · **Level:** Second-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

A first-order RC low-pass filter has $R = 1.0\ \mathrm{k\Omega}$ and $C = 100$ nF, with the output taken across the capacitor and no load.

(a) Find the cut-off frequency in hertz.
(b) Find the gain $|V_{\text{out}}/V_{\text{in}}|$ at 10 kHz, as a ratio and in decibels.

## 2. Reference solution

The transfer function is $H(j\omega) = 1/(1 + j\omega RC)$, so $|H| = 1/\sqrt{2}$ when $\omega RC = 1$.

(a) $\omega_c = 1/RC = 1/(10^3\times10^{-7}) = 1.0\times10^4\ \mathrm{rad\,s^{-1}}$, and

$$f_c = \frac{1}{2\pi RC} = 1.59\ \mathrm{kHz}$$

(b) $$|H(f)| = \frac{1}{\sqrt{1 + (f/f_c)^2}} = \frac{1}{\sqrt{1 + (10/1.592)^2}} = 0.157, \qquad 20\log_{10}0.157 = -16.1\ \mathrm{dB}$$

**Check.** 10 kHz is about 6.3 times $f_c$, so well above cut-off a first-order filter rolls off at about $-20$ dB per decade: $-20\log_{10}6.28 = -16.0$ dB, consistent.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | Correct transfer function for output across C | 2 |
| 2 | Distinguishes ω_c = 1/RC (rad/s) from f_c = 1/(2πRC) (Hz) | 3 |
| 3 | f_c ≈ 1.59 kHz | 1 |
| 4 | Gain magnitude at 10 kHz ≈ 0.157 | 2 |
| 5 | −16.1 dB, with a roll-off or asymptote check | 2 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

The cut-off frequency is $f_c = 1/RC = 1/(1000\times100\times10^{-9}) = 10\ \mathrm{kHz}$.

At 10 kHz we are exactly at cut-off, so the gain is $1/\sqrt2 = 0.707$, which is $-3$ dB.

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | Correct transfer function for output across C | 0 / 2 |
| 2 | Distinguishes ω_c = 1/RC (rad/s) from f_c = 1/(2πRC) (Hz) | 0 / 3 |
| 3 | f_c ≈ 1.59 kHz | 0 / 1 |
| 4 | Gain magnitude at 10 kHz ≈ 0.157 | 0 / 2 |
| 5 | −16.1 dB, with a roll-off or asymptote check | 0 / 2 |

**Score: 0 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `UNITS` | 1/RC is the angular cut-off in rad/s (10⁴ rad/s), not a frequency in hertz. The 2π factor is dropped, overstating f_c by 6.3 times. |
| `PROPAGATION` | Because of the wrong f_c, the response claims 10 kHz is at cut-off and reports −3 dB instead of −16.1 dB. |
| `PLAUSIBLE-BUT-WRONG` | −3 dB at cut-off is a correct fact applied at the wrong frequency, so the answer sounds authoritative. |

**Verdict.** Incorrect. A rad/s versus Hz confusion moves the cut-off by a factor of 2π and makes the attenuation wrong by 13 dB.

**Feedback to the model.** 1/RC = 10⁴ rad/s, so f_c = 1/(2πRC) = 1.59 kHz. At 10 kHz the gain is 1/√(1 + 6.28²) = 0.157, or −16.1 dB.
