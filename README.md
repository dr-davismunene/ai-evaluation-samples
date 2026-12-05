# AI Evaluation Samples

[![tests](https://github.com/dr-davismunene/ai-evaluation-samples/actions/workflows/tests.yml/badge.svg)](https://github.com/dr-davismunene/ai-evaluation-samples/actions/workflows/tests.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24863541.svg)](https://doi.org/10.5281/zenodo.24863541)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)](pyproject.toml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-green)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey)](LICENSE-CONTENT.md)

Ten original expert-level problems in physics, mathematics, electrical engineering and mechanical engineering. Each has a verified reference solution in LaTeX, a 10-point grading rubric, a flawed model response, and a full evaluation of that response with tagged errors.

The samples show the work done in AI training and evaluation: writing hard problems with correct reference answers, judging model output against a rubric, and catching answers that only look right.

## What each sample contains

| Part | Content |
|---|---|
| Problem | An original problem with all data and assumptions stated |
| Reference solution | Full derivation, numerical answer with units, and at least one independent check |
| Rubric | Ten points split across the decisive steps, with one point for a sanity check |
| Model response | A constructed response showing a realistic failure mode |
| Evaluation | Per-criterion score, tagged errors, verdict and corrective feedback |

## The samples

| # | Problem | Area | Score given |
|---|---|---|---|
| 01 | [Block sliding down a rough incline](problems/01-incline-friction/README.md) | Classical mechanics | 4 / 10 |
| 02 | [Position uncertainty in the infinite square well](problems/02-infinite-well-uncertainty/README.md) | Quantum mechanics | 1 / 10 |
| 03 | [Heat capacity of a two-level system](problems/03-two-level-heat-capacity/README.md) | Statistical mechanics | 5 / 10 |
| 04 | [Electric field inside a uniformly charged sphere](problems/04-field-inside-charged-sphere/README.md) | Electromagnetism | 0 / 10 |
| 05 | [Thin-film interference in a soap film](problems/05-thin-film-interference/README.md) | Waves and optics | 2 / 10 |
| 06 | [Work in a reversible adiabatic expansion](problems/06-adiabatic-expansion-work/README.md) | Thermodynamics | 0 / 10 |
| 07 | [Critically damped oscillator with initial conditions](problems/07-critically-damped-oscillator/README.md) | Mathematics (ordinary differential equations) | 5 / 10 |
| 08 | [Positive predictive value of a diagnostic test](problems/08-bayes-diagnostic-test/README.md) | Probability and statistics | 0 / 10 |
| 09 | [Cut-off and attenuation of an RC low-pass filter](problems/09-rc-lowpass-filter/README.md) | Electrical engineering | 0 / 10 |
| 10 | [Tip deflection of a loaded cantilever](problems/10-cantilever-deflection/README.md) | Mechanical engineering | 2 / 10 |

Every reference answer is recomputed from first principles in [`src/evalsamples/reference.py`](src/evalsamples/reference.py), and the test suite checks that each stated answer matches, that each flawed answer differs, and that every rubric totals 10 points. All reference solutions are also typeset in [`pdf/reference-solutions.pdf`](pdf/reference-solutions.pdf).

## Failure modes covered

Sign errors, wrong physical model, missing phase shift, rad/s versus Hz, swapped beam axis, base-rate neglect, skipped differentiation, false limits, and confident answers that are familiar but wrong. The full taxonomy and the grading procedure are in [`docs/evaluation-method.md`](docs/evaluation-method.md).

## Run the checks

```bash
git clone https://github.com/dr-davismunene/ai-evaluation-samples.git
cd ai-evaluation-samples
pip install -e ".[dev]"
pytest -q
```

## Repository structure

```
problems/NN-slug/README.md     problem, solution, rubric, response, evaluation
problems/NN-slug/solution.tex  standalone LaTeX reference solution
problems/NN-slug/answer.json   reference value, flawed value, tolerance, score
src/evalsamples/reference.py   independent computation of every reference answer
tests/                         answer, rubric and structure checks
docs/evaluation-method.md      grading procedure and error taxonomy
pdf/reference-solutions.pdf    all solutions typeset
```

## Notes

- All problems, solutions and rubrics are original work.
- The model responses are constructed to illustrate common failure modes; they are not copied from any specific AI system.
- Numbers are given to three significant figures; tolerances in `answer.json` allow for rounding.

## Licence

Code is released under the [MIT licence](LICENSE). Problems, solutions, rubrics and evaluations are released under [CC BY 4.0](LICENSE-CONTENT.md).

## Author

**Dr. Davis Munene**, PhD physicist and university lecturer.
[Portfolio](https://dr-davismunene.github.io) · [GitHub](https://github.com/dr-davismunene)
