# Positive predictive value of a diagnostic test

**Area:** Probability and statistics · **Level:** First-year university · **Files:** [`solution.tex`](solution.tex), [`answer.json`](answer.json)

## 1. Problem

A condition affects 1% of a population. A screening test detects it in 95% of people who have it (sensitivity) and correctly returns negative for 90% of people who do not (specificity). A randomly chosen person tests positive. What is the probability that they have the condition?

## 2. Reference solution

Let $D$ be "has the condition" and $+$ "tests positive". By Bayes' theorem:

$$P(D\mid+) = \frac{P(+\mid D)P(D)}{P(+\mid D)P(D) + P(+\mid \bar D)P(\bar D)} = \frac{0.95\times0.01}{0.95\times0.01 + 0.10\times0.99}$$

$$P(D\mid+) = \frac{0.0095}{0.0095 + 0.099} = \frac{0.0095}{0.1085} = 0.0876 \approx 8.8\%$$

**Check with counts.** In 10,000 people, 100 have the condition and 95 of them test positive; of the 9,900 without it, 990 test positive. So $95/(95 + 990) = 8.8\%$ of positives are true positives. The low base rate means false positives dominate.

## 3. Grading rubric (10 points)

| # | Criterion | Points |
|---|---|---|
| 1 | Defines events and identifies P(D | +) as the target | 1 |
| 2 | Bayes' theorem with the base rate in the denominator | 3 |
| 3 | Uses the false-positive rate 1 − specificity = 0.10 | 2 |
| 4 | Correct value ≈ 8.8% | 2 |
| 5 | Interpretation: the low base rate makes most positives false | 2 |

## 4. Model response under review

> This response was written to show a typical failure. It is a constructed example, not output copied from a specific model.

The test is 95% accurate for people with the condition, so a positive result means a 95% chance that the person has it. Taking specificity into account as well, the test is reliable, so the probability is about **95%**.

## 5. Evaluation

| # | Criterion | Awarded |
|---|---|---|
| 1 | Defines events and identifies P(D | +) as the target | 0 / 1 |
| 2 | Bayes' theorem with the base rate in the denominator | 0 / 3 |
| 3 | Uses the false-positive rate 1 − specificity = 0.10 | 0 / 2 |
| 4 | Correct value ≈ 8.8% | 0 / 2 |
| 5 | Interpretation: the low base rate makes most positives false | 0 / 2 |

**Score: 0 / 10**

**Errors found**

| Tag | Explanation |
|---|---|
| `CONCEPT` | Confuses P(+ | D) (sensitivity) with P(D | +). This is the inverse-probability fallacy. |
| `BASE-RATE-NEGLECT` | The 1% prevalence is never used. With a rare condition, false positives from the 99% outnumber true positives. |
| `FALSE-CONFIDENCE` | 'The test is reliable' is asserted without calculation; specificity is mentioned but not used. |

**Verdict.** Incorrect. The response reports the sensitivity as the answer; the true value is about 8.8%, over ten times smaller.

**Feedback to the model.** Use Bayes' theorem with the 1% base rate: 0.0095 / (0.0095 + 0.099) = 8.8%. A count check with 10,000 people makes the false positives visible.
