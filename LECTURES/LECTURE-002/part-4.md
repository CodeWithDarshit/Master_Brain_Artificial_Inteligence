# Lecture 002 — Part 4: Chain Rule, Computational Graphs and Backpropagation

## Learning objectives

Explain the chain rule, computational graphs, forward pass, backward pass, sigmoid derivatives, and gradient calculation for a single artificial neuron. Implement and test backpropagation using Python without an automatic-differentiation library.

## 1. Chain rule

If u=f(x) and y=g(u), then:

`dy/dx = (dy/du)(du/dx)`

Example: u=x² and y=3u+2. Then dy/du=3 and du/dx=2x, so dy/dx=6x.

The chain rule composes local derivatives along a dependency path.

## 2. Computational graph

A computational graph represents calculations as nodes and dependencies as directed edges. The forward pass evaluates the graph and stores intermediate values. The backward pass applies the chain rule in reverse dependency order to compute derivatives.

For u=x², v=3u, L=v+2:
- dL/dv = 1
- dv/du = 3
- du/dx = 2x
- dL/dx = 1×3×2x = 6x

At x=2, dL/dx=12.

## 3. A single sigmoid neuron

Pre-activation:

`z = wx + b`

Sigmoid activation:

`y_hat = σ(z) = 1/(1+e^(−z))`

Single-example squared error:

`L = (y_hat − y)^2`

Sigmoid derivative:

`dσ/dz = σ(z)(1−σ(z))`

By the chain rule:

`dL/dw = 2(y_hat−y) × y_hat(1−y_hat) × x`

`dL/db = 2(y_hat−y) × y_hat(1−y_hat)`

These are analytical derivatives for this specific activation and loss pairing. Other loss functions and activations produce different derivative expressions.

## 4. Forward and backward passes

Forward:
1. Receive input x.
2. Calculate z=wx+b.
3. Apply sigmoid to obtain prediction.
4. Calculate loss against target.

Backward:
1. Calculate dL/dy_hat.
2. Calculate dy_hat/dz.
3. Calculate dz/dw and dz/db.
4. Multiply local derivatives along each path.
5. Use the resulting gradients to update parameters.

## 5. Code practical

Implementation:
`examples/lecture_002/backpropagation_single_neuron.py`

Run:
```bash
python examples/lecture_002/backpropagation_single_neuron.py
```

Tests:
```bash
python -m unittest tests.test_lecture_002_backpropagation -v
```

The tests compare analytical derivatives with central finite-difference approximations. This is called a numerical gradient check. It is a useful debugging method, not a proof for every possible input.

## 6. Thinking before coding

- Identify the computation graph and parameter dependencies.
- Write the forward equations before writing Python.
- Derive local derivatives separately.
- Apply the chain rule in reverse order.
- Check analytical gradients against finite differences.
- Only then add parameter updates and training loops.

## 7. Limitations

This practical contains one sigmoid neuron and a small batch-gradient-descent loop. It is not a deep neural network, does not use GPUs, and is not a production framework. The example uses mean squared error; classification systems commonly use other objectives such as binary cross-entropy.

## 8. Google DeepMind research connection

Andrychowicz et al., *Learning to learn by gradient descent by gradient descent* (NeurIPS 2016), studies learned optimizers whose update rules are represented by recurrent neural networks. It demonstrates a research direction beyond manually specified optimizer rules. It does not imply that learned optimizers universally outperform conventional methods.

Paper: https://proceedings.neurips.cc/paper/2016/hash/fb87582825f9d28a8d42c5e5e5e8b23d-Abstract.html

## 9. Research notebook

Use `LECTURES/LECTURE-002/research_notebook_part4.md` to record gradient-check errors, learning curves, parameter settings, software versions, and limitations. Do not report unexecuted results.

## 10. Assignment

1. Derive dL/dw and dL/db for the stated model.
2. Explain why the backward pass follows reverse dependency order.
3. Compare analytical gradients with finite differences.
4. Change the input and target and inspect the gradient signs.
5. Explain why a single neuron cannot represent every possible classification boundary.
6. Distinguish a numerical gradient check from a formal proof.

## Next part

Lecture 002 Part 5: Multi-Layer Neural Networks, Matrix Calculus, Vectorization and Backpropagation Across Layers.
