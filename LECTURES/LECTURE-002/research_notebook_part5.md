# Research Notebook — MBAI-L002-RQ05

## Research question
Does the manually derived backpropagation for a two-layer sigmoid network agree with a central finite-difference gradient estimate?

## Hypothesis
For the fixed toy inputs, parameters, and a suitable finite-difference epsilon, the analytical gradient should closely match the numerical estimate.

## Model and shapes
- X: (m, 2)
- W1: (2, 2), b1: (1, 2)
- A1: (m, 2)
- W2: (2, 1), b2: (1, 1)
- Y and A2: (m, 1)

## Equations
Z1 = X @ W1 + b1; A1 = sigmoid(Z1)
Z2 = A1 @ W2 + b2; A2 = sigmoid(Z2)
L = mean((A2 - Y)^2)

dZ2 = (2/m)(A2-Y) * A2(1-A2)
dW2 = A1.T @ dZ2; db2 = sum(dZ2, axis=0)
dA1 = dZ2 @ W2.T
dZ1 = dA1 * A1(1-A1)
dW1 = X.T @ dZ1; db1 = sum(dZ1, axis=0)

## Procedure
1. Install the project development dependencies.
2. Run the example script and full pytest suite.
3. Compare one or more analytical parameter gradients with central finite differences.
4. Record Python, NumPy, and pytest versions.
5. Repeat after changing epsilon and one model parameter.

## Results
| Measurement | Result |
|---|---|
| Local execution | Not yet measured |
| Full test suite | Not yet measured |
| Gradient-check absolute error | Not yet measured |
| Initial/final training loss | Not yet measured |

## Evidence classification
- Equations: mathematical derivation.
- Python implementation: software artifact.
- Test result: pending local/CI execution evidence.
- Toy OR task: synthetic educational dataset, not real-world validation.
- No biological, clinical, or wet-lab experiment is performed.

## Reproducibility
- Code: examples/lecture_002/multilayer_network.py
- Tests: tests/test_lecture_002_multilayer_network.py
- Dependency: NumPy (installed by the project's dev extra).
- Run: python -m pip install -e ".[dev]" && python -m pytest -q
