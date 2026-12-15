# Research Notebook — MBAI-L002-RQ03

## Research question
How does the learning rate affect convergence behavior for gradient descent on the one-dimensional objective L(w)=(w−5)²?

## Hypothesis
For a positive learning rate in a suitable range, repeated gradient updates reduce the loss. If the learning rate is too large, updates may oscillate or diverge.

## Mathematical setup
- Objective: L(w)=(w−5)²
- Derivative: dL/dw=2(w−5)
- Update: w(t+1)=w(t)−α·2(w(t)−5)
- Initial parameter: w(0)=0

## Experimental variables
- Independent variable: learning rate α
- Dependent variables: parameter value and loss at each iteration
- Controlled variables: objective, target, initial parameter, number of iterations

## Procedure
1. Run the supplied Python program with α=0.01, 0.1, and 0.5.
2. Record loss after each update.
3. Compare convergence speed and stability.
4. Repeat with a deliberately excessive learning rate only as a numerical simulation.
5. Preserve exact commands, outputs, and software version.

## Evidence log
No measurements are claimed in this template. Enter actual run outputs here after executing the experiment.

| Learning rate | Iterations | Final parameter | Final loss | Stability notes |
|---|---:|---:|---:|---|
| 0.01 | Not measured | Not measured | Not measured | Pending |
| 0.1 | Not measured | Not measured | Not measured | Pending |
| 0.5 | Not measured | Not measured | Not measured | Pending |

## Interpretation questions
- Does loss decrease monotonically for each tested learning rate?
- How does the distance from the target change?
- Which result follows from the exact recurrence relation, and which is confirmed by program output?
- What changes when the objective is non-convex or has many parameters?

## Reproducibility
- Code: `examples/lecture_002/calculus_gradient_descent.py`
- Tests: `tests/test_lecture_002_calculus.py`
- Status: planned experiment; results not yet measured.
