# Lecture 002 — Part 3: Calculus, Derivatives, Gradients and Optimization

## Learning objectives

By the end of this part, learners should be able to explain functions, slope, derivatives, partial derivatives, gradients, loss functions, learning rate, and the gradient-descent update rule.

## 1. Functions

A function maps an input to an output according to a rule. For example, f(x) = x². In Python:

```python
def square(x):
    return x * x
```

The function name, parameter, expression, and return value are different parts of a program. A mathematical function is an abstract mapping; a Python function is a program construct that can implement such a mapping.

## 2. Slope and derivative

For two points, the average slope is:

`m = (y2 - y1) / (x2 - x1)`

The derivative is the limit of average rate of change as the input interval approaches zero:

`f'(x) = lim(h→0) [f(x+h)-f(x)]/h`

For f(x)=x², the derivative is f'(x)=2x. At x=2, the instantaneous slope is 4.

The derivative's sign indicates local increase or decrease. A zero derivative identifies a stationary point, not automatically a minimum.

## 3. Partial derivatives and gradients

For a function of multiple parameters, a partial derivative measures change with respect to one parameter while holding the others fixed. The gradient collects all partial derivatives:

`∇L(θ) = [∂L/∂θ1, ∂L/∂θ2, ...]`

The gradient points in the direction of steepest local increase in a differentiable scalar function under the standard Euclidean geometry.

## 4. Loss and optimization

Consider:

`L(w) = (w - 5)²`

Its derivative is:

`dL/dw = 2(w - 5)`

The minimum is at w=5, where the loss is zero.

Gradient descent updates a parameter by:

`w_next = w_current - learning_rate × gradient`

For a vector of parameters:

`θ_next = θ_current - α ∇L(θ_current)`

The learning rate controls step size. A rate that is too small can make progress slow; a rate that is too large can cause overshooting or divergence.

## 5. Code practical

Run:

```bash
python examples/lecture_002/calculus_gradient_descent.py
```

The implementation is in `examples/lecture_002/calculus_gradient_descent.py`. It records each iteration's parameter, loss, gradient, and next parameter. It is a one-dimensional mathematical simulation, not a trained neural network.

Run tests:

```bash
python -m unittest tests.test_lecture_002_calculus -v
```

## 6. Thinking before coding

1. Define the objective: minimize (w−5)².
2. Identify the parameter: w.
3. Differentiate the objective: 2(w−5).
4. Choose an initial value and learning rate.
5. Apply the update repeatedly.
6. Record loss to check whether the algorithm is making progress.
7. Test edge cases such as invalid learning rates and negative step counts.

## 7. Important limitations

This example is convex and has one parameter. Real neural-network objectives can be non-convex, high-dimensional, noisy, and computationally expensive. Gradient descent does not guarantee a global optimum for every such problem.

## 8. Research connection

Google DeepMind's 2016 paper *Learning to learn by gradient descent by gradient descent* reframes optimizer design as a learning problem: a learned optimizer can itself be trained to update parameters. This is a research extension beyond ordinary gradient descent, not a claim that all learned optimizers outperform standard optimizers in every setting.

Google Research's 2023 work on continuous-time models of gradient-descent dynamics studies instability and oscillatory behavior, connecting learning-rate choices to the geometry of the loss landscape.

## 9. Assignment

1. Compute the derivative of f(x)=3x²+2x+1.
2. Find the gradient of L(a,b)=(a−2)²+(b−3)².
3. Run the code with learning rates 0.01, 0.1, and 0.5. Compare the loss traces.
4. Explain why a very large learning rate may fail.
5. State clearly which observations are mathematical derivations and which are software execution results.

## 10. Next part

Lecture 002 Part 4: Chain Rule and Backpropagation — how gradients move backward through a computational graph.
