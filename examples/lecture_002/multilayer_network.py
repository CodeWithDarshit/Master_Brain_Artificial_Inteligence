"""MASTER BRAIN AI — Lecture 002, Part 5.

A small 2-layer sigmoid network implemented with NumPy.
Architecture: input(2) -> hidden(2) -> output(1).
This is a transparent educational implementation, not a production framework.
"""
from __future__ import annotations

import numpy as np


def sigmoid(values: np.ndarray) -> np.ndarray:
    """Apply the sigmoid activation element-wise."""
    return 1.0 / (1.0 + np.exp(-values))


def validate_data(inputs: np.ndarray, targets: np.ndarray) -> None:
    """Reject malformed datasets before matrix operations begin."""
    if inputs.ndim != 2 or inputs.shape[1] != 2:
        raise ValueError("inputs must have shape (number_of_samples, 2)")
    if targets.ndim != 2 or targets.shape != (inputs.shape[0], 1):
        raise ValueError("targets must have shape (number_of_samples, 1)")
    if inputs.shape[0] == 0:
        raise ValueError("dataset must contain at least one sample")


def forward(
    inputs: np.ndarray,
    weights_1: np.ndarray,
    bias_1: np.ndarray,
    weights_2: np.ndarray,
    bias_2: np.ndarray,
) -> dict[str, np.ndarray]:
    """Run the vectorized forward pass and retain values for backpropagation."""
    z1 = inputs @ weights_1 + bias_1
    activation_1 = sigmoid(z1)
    z2 = activation_1 @ weights_2 + bias_2
    prediction = sigmoid(z2)
    return {
        "z1": z1,
        "activation_1": activation_1,
        "z2": z2,
        "prediction": prediction,
    }


def mean_squared_error(prediction: np.ndarray, targets: np.ndarray) -> float:
    """Return mean squared error over all samples and output units."""
    return float(np.mean((prediction - targets) ** 2))


def backward(
    inputs: np.ndarray,
    targets: np.ndarray,
    weights_1: np.ndarray,
    weights_2: np.ndarray,
    cache: dict[str, np.ndarray],
) -> dict[str, np.ndarray]:
    """Calculate gradients for both layers using the chain rule."""
    sample_count = inputs.shape[0]
    prediction = cache["prediction"]
    activation_1 = cache["activation_1"]

    # dL/dZ2: derivative of MSE, followed by output sigmoid derivative.
    d_z2 = (2.0 / sample_count) * (prediction - targets) * prediction * (1.0 - prediction)
    d_weights_2 = activation_1.T @ d_z2
    d_bias_2 = np.sum(d_z2, axis=0, keepdims=True)

    # Carry the gradient backward through the second weight matrix.
    d_activation_1 = d_z2 @ weights_2.T
    d_z1 = d_activation_1 * activation_1 * (1.0 - activation_1)
    d_weights_1 = inputs.T @ d_z1
    d_bias_1 = np.sum(d_z1, axis=0, keepdims=True)

    return {
        "weights_1": d_weights_1,
        "bias_1": d_bias_1,
        "weights_2": d_weights_2,
        "bias_2": d_bias_2,
    }


def train(
    inputs: np.ndarray,
    targets: np.ndarray,
    learning_rate: float = 1.0,
    epochs: int = 2000,
) -> dict[str, np.ndarray | list[float]]:
    """Train the network with full-batch gradient descent."""
    validate_data(inputs, targets)
    if learning_rate <= 0:
        raise ValueError("learning_rate must be positive")
    if epochs < 0:
        raise ValueError("epochs cannot be negative")

    # Fixed, small, non-identical values make this lesson reproducible.
    weights_1 = np.array([[0.10, -0.20], [0.15, 0.25]], dtype=float)
    bias_1 = np.zeros((1, 2), dtype=float)
    weights_2 = np.array([[0.30], [-0.35]], dtype=float)
    bias_2 = np.zeros((1, 1), dtype=float)
    loss_history: list[float] = []

    for _ in range(epochs):
        cache = forward(inputs, weights_1, bias_1, weights_2, bias_2)
        loss_history.append(mean_squared_error(cache["prediction"], targets))
        gradients = backward(inputs, targets, weights_1, weights_2, cache)

        # Gradient descent updates each parameter matrix in place.
        weights_1 -= learning_rate * gradients["weights_1"]
        bias_1 -= learning_rate * gradients["bias_1"]
        weights_2 -= learning_rate * gradients["weights_2"]
        bias_2 -= learning_rate * gradients["bias_2"]

    final_cache = forward(inputs, weights_1, bias_1, weights_2, bias_2)
    return {
        "weights_1": weights_1,
        "bias_1": bias_1,
        "weights_2": weights_2,
        "bias_2": bias_2,
        "predictions": final_cache["prediction"],
        "loss_history": loss_history,
    }


def main() -> None:
    # OR dataset: each row is one sample with two input features.
    inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    targets = np.array([[0], [1], [1], [1]], dtype=float)

    result = train(inputs, targets)
    print("MASTER BRAIN AI — Multi-Layer Neural Network")
    print("Input shape:", inputs.shape)
    print("Hidden weight shape:", result["weights_1"].shape)
    print("Output weight shape:", result["weights_2"].shape)
    print("Predictions:")
    print(np.round(result["predictions"], 3))
    print("Initial recorded loss:", round(result["loss_history"][0], 6))
    print("Final recorded loss:", round(result["loss_history"][-1], 6))


if __name__ == "__main__":
    main()
