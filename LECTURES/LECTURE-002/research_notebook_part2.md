# MASTER BRAIN AI — Lecture 002 Part 2 Research Notebook

## Entry MBAI-L002-RQ02

**Title:** Mathematical correctness of probability and information-theory teaching functions  
**Status:** Proposed; test execution evidence not yet recorded.

### Research question
Can the probability and information-theory functions in the teaching implementation reproduce hand-calculated values and satisfy basic mathematical properties on a defined test set?

### Hypothesis
The implementation will reproduce reference values within a declared numerical tolerance, reject invalid distributions, and return non-negative entropy and KL divergence for valid finite distributions.

### Independent variables
Probability vectors and event probabilities supplied to each function.

### Dependent variables
Computed posterior, expectation, variance, entropy, cross-entropy, and KL divergence.

### Controls
Fixed inputs, deterministic arithmetic, fixed logarithm base, and declared numerical tolerance.

### Procedure
1. Run the practical using the documented command.
2. Run the focused unit-test file.
3. Compare the Bayes posterior and fair-die expectation with hand calculations.
4. Check entropy of a fair coin and a certain outcome.
5. Check KL divergence for identical distributions and a distinct valid pair.
6. Record Python version, commands, outputs, and test result.
7. Add tests for invalid distributions and edge cases before extending the implementation.

### Results
Not yet recorded. Do not infer a test pass from the existence of test code.

### Limitations
These tests check a small deterministic implementation and selected mathematical properties. They do not validate uncertainty estimates from a trained AI model, nor do they establish performance on real-world data.

### Next step
Study numerical stability, calibration metrics, and probability estimation on a carefully selected public dataset in a later milestone.
