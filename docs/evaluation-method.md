# Evaluation method

This is the procedure used for every sample in this repository. It follows the way I mark university examinations and moderate them with a second examiner.

## 1. Write and verify the reference solution first

- State every assumption (for example, frictionless pulley, no load on the filter, normal incidence).
- Derive the result symbolically before substituting numbers.
- Check the answer three ways where possible: units, a limiting case, and an independent route (energy instead of forces, counts instead of probabilities).
- Encode the final value in `answer.json` and recompute it in code (`src/evalsamples/reference.py`); the tests fail if the two disagree.

## 2. Build a rubric that rewards reasoning, not just the final number

- Ten points per problem, split into five to seven criteria.
- Most points go to the decisive physical or mathematical step (the friction direction, the enclosed charge, the phase shift), not to arithmetic.
- One point is always reserved for a sanity check, because checking is what separates a reliable solver from a lucky one.
- Method marks carry forward: a correct method applied to an earlier wrong value still earns its marks, and the propagated error is tagged rather than penalised twice.

## 3. Grade the response against the rubric

- Award each criterion independently and record the score.
- Tag every error with one label from the taxonomy below and explain it in one or two sentences.
- Give a one-line verdict and feedback that would let the model, or a student, fix the answer.

## 4. Watch for answers that only look right

The most valuable errors to catch are the plausible ones: a familiar formula used outside its range, a correct fact applied at the wrong point, or a confident tone with no derivation. Several samples are built around exactly this.

## Error taxonomy

| Tag | Meaning |
|---|---|
| `SIGN` | Sign or direction error |
| `LIMIT` | Fails an obvious limiting case or physical bound |
| `PROPAGATION` | Correct method applied to an earlier wrong value |
| `CONCEPT` | Wrong physical or mathematical principle |
| `PLAUSIBLE-BUT-WRONG` | Familiar-looking result that does not answer this problem |
| `FALSE-CONFIDENCE` | Unjustified certainty or appeal to authority |
| `HEURISTIC-AS-RESULT` | Rule of thumb presented as a derived result |
| `INTERNAL-INCONSISTENCY` | Contradicts its own earlier working |
| `MISSING-JUSTIFICATION` | Key step asserted without argument |
| `MISSING-PHYSICS` | Omits an effect the problem requires |
| `WRONG-MODEL` | Uses a formula for a different situation |
| `ALGEBRA` | Algebra or calculus slip |
| `UNVERIFIED` | Answer not checked against the given conditions |
| `BASE-RATE-NEGLECT` | Ignores the prior probability |
| `UNITS` | Unit or dimension error |
| `GEOMETRY` | Wrong geometry or orientation |
