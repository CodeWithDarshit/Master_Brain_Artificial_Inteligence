# Research Notebook — MBAI-L002-RQ04

## Research question
Do analytical gradients derived with the chain rule agree with numerical finite-difference estimates for a single sigmoid neuron?

## Model
- z = wx + b
- y_hat = sigmoid(z)
- L = (y_hat − y)^2

## Analytical derivatives
- dL/dw = 2(y_hat−y) y_hat(1−y_hat) x
- dL/db = 2(y_hat−y) y_hat(1−y_hat)

## Numerical gradient check
For a parameter q, central finite difference estimates:

`[L(q+ε) − L(q−ε)] / (2ε)`

Use a small epsilon, document it, and test multiple values. Finite differences can be affected by floating-point precision and epsilon choice.

## Hypothesis
For ordinary finite inputs and a suitable epsilon, numerical estimates should be close to the analytical gradients.

## Procedure
1. Run the unit tests.
2. Run the practical script.
3. Try several input, target, weight, and bias values.
4. Record analytical and numerical gradients and absolute error.
5. Repeat with multiple epsilon values.

## Results table

| Case | Analytical dL/dw | Numerical dL/dw | Absolute error | Status |
|---|---:|---:|---:|---|
| Baseline | Not measured | Not measured | Not measured | Pending |
| Alternate input | Not measured | Not measured | Not measured | Pending |
| Alternate parameters | Not measured | Not measured | Not measured | Pending |

## Evidence classification
- Equations: mathematical derivation.
- Python output: software execution evidence after the run.
- Gradient agreement: numerical verification within a stated tolerance, not a formal proof.
- No biological or clinical experiment is involved.

## Reproducibility
- Code: `examples/lecture_002/backpropagation_single_neuron.py`
- Tests: `tests/test_lecture_002_backpropagation.py`
- Dependency: Python standard library only.
- Execution status: not yet measured in this notebook.
