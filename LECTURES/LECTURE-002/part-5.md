# Lecture 002 — Part 5: Multi-Layer Neural Networks, Matrices and Backpropagation

## Learning objectives
By the end, explain layers, tensor shapes, matrix multiplication, vectorized forward propagation, chain-rule backpropagation across two layers, and gradient checking. Implement a small network in Python with NumPy.

## 1. Why multiple layers?
A single neuron computes one transformation. A network composes transformations so later layers can represent patterns built from earlier features. This lesson uses two inputs, two hidden neurons, and one output neuron. It is a small educational model, not a general intelligence system.

## 2. Shapes before formulas
For a batch of n examples:
- X: (n, 2)
- W1: (2, 2), b1: (1, 2)
- Z1 and A1: (n, 2)
- W2: (2, 1), b2: (1, 1)
- Z2 and prediction: (n, 1)

The inner dimensions of matrix multiplication must match. Thus (n, 2) @ (2, 2) produces (n, 2).

## 3. Forward pass
Z1 = X W1 + b1
A1 = sigmoid(Z1)
Z2 = A1 W2 + b2
A2 = sigmoid(Z2)
L = mean((A2 - Y)^2)

Bias rows are broadcast across the batch by NumPy. Broadcasting is convenient, but shapes must be checked deliberately.

## 4. Backpropagation across layers
Let m be the number of examples. For this mean-squared-error and sigmoid-output model:

dZ2 = (2/m)(A2-Y) * A2(1-A2)
dW2 = A1 transpose @ dZ2
db2 = sum_rows(dZ2)

dA1 = dZ2 @ W2 transpose
dZ1 = dA1 * A1(1-A1)
dW1 = X transpose @ dZ1
db1 = sum_rows(dZ1)

The symbol * means element-wise multiplication; @ means matrix multiplication. Backpropagation computes gradients. Gradient descent then updates parameters: W := W - learning_rate * dW.

## 5. Why vectorization?
A batch can be processed using matrix operations rather than writing a separate Python loop for every sample and neuron. NumPy delegates many numerical operations to optimized native libraries. Vectorization improves clarity and often performance, but does not change the underlying mathematics.

## 6. Implementation
Code: examples/lecture_002/multilayer_network.py
Tests: tests/test_lecture_002_multilayer_network.py

Install and run:
```bash
python -m pip install -e ".[dev]"
python examples/lecture_002/multilayer_network.py
python -m pytest -q
```

## 7. Thinking before coding
1. Define the task and dataset.
2. Write each matrix shape beside its symbol.
3. Check every multiplication's inner dimensions.
4. Derive gradients from the loss backwards.
5. Distinguish element-wise multiplication from matrix multiplication.
6. Verify an analytical gradient with finite differences.
7. Only then add the training update.

## 8. Limitations and scientific status
This is a deterministic, tiny, fully connected sigmoid network trained on a toy OR dataset. It is a software demonstration. It is not evidence of human-like reasoning, consciousness, biological brain equivalence, or clinical capability. The chosen MSE objective is for teaching; other tasks often use different losses and activations.

## 9. Brain-science connection
Biological brains contain heterogeneous neurons, synapses, recurrent circuits, neuromodulators, and multiple forms of plasticity. This feed-forward network is an engineered mathematical model, not a biological brain simulation. Backpropagation is a standard machine-learning training method; it should not be described as the established exact learning algorithm of the brain.

## 10. MASTER BRAIN AI architecture connection
This network is a first trainable computational building block. Future system components will need explicit interfaces for data ingestion, feature extraction, model inference, memory retrieval, planning, tool use, safety checks, monitoring, and evaluation. Those components are not implemented by this two-layer example.

## 11. Research notebook and evidence
Use research_notebook_part5.md. Record environment versions, commands, outputs, loss values, test results, and gradient-check error. Mark measurements as pending until run. Do not present toy-data performance as real-world capability.

## 12. Assignment
1. Explain each matrix shape.
2. Explain why X @ W1 has shape (n, 2).
3. In your own words, distinguish @ from *.
4. Derive dW2 and dW1.
5. Change the hidden-layer width from 2 to 3 (update all affected shapes consistently).
6. Add a second gradient-check case.
7. Run tests locally and record the exact result.

## Next part
Lecture 002 Part 6: Loss Functions, Classification, Softmax, Cross-Entropy and Model Evaluation.
