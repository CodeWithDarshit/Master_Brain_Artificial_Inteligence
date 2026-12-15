"""MASTER BRAIN AI — Lecture 002, Part 4.

A transparent, dependency-free single-neuron backpropagation example.
Model: y_hat = sigmoid(w*x + b)
Loss:  L = (y_hat - y)^2

This is a teaching implementation, not a production training framework.
"""

from __future__ import annotations

import math


def sigmoid(value: float) -> float:
    """Numerically stable sigmoid for ordinary finite teaching inputs."""
    if value >= 0:
        return 1.0 / (1.0 + math.exp(-value))
    exp_value = math.exp(value)
    return exp_value / (1.0 + exp_value)


def forward(input_value: float, weight: float, bias: float) -> tuple[float, float]:
    """Return (pre-activation z, prediction y_hat)."""
    z = weight * input_value + bias
    prediction = sigmoid(z)
    return z, prediction


def squared_error(prediction: float, target: float) -> float:
    """Single-example squared error."""
    return (prediction - target) ** 2


def backward(
    input_value: float,
    target: float,
    weight: float,
    bias: float,
) -> dict[str, float]:
    """Compute analytical gradients using the chain rule."""
    z, prediction = forward(input_value, weight, bias)

    # dL/dy_hat for L = (y_hat - y)^2
    d_loss_d_prediction = 2.0 * (prediction - target)

    # d(y_hat)/dz for sigmoid activation
    d_prediction_d_z = prediction * (1.0 - prediction)

    # dz/dw = x and dz/db = 1
    d_z_d_weight = input_value
    d_z_d_bias = 1.0

    # Chain rule: multiply local derivatives along the graph.
    d_loss_d_z = d_loss_d_prediction * d_prediction_d_z
    d_loss_d_weight = d_loss_d_z * d_z_d_weight
    d_loss_d_bias = d_loss_d_z * d_z_d_bias

    return {
        "z": z,
        "prediction": prediction,
        "loss": squared_error(prediction, target),
        "d_loss_d_prediction": d_loss_d_prediction,
        "d_prediction_d_z": d_prediction_d_z,
        "d_loss_d_weight": d_loss_d_weight,
        "d_loss_d_bias": d_loss_d_bias,
    }


def train(
    examples: list[tuple[float, float]],
    initial_weight: float = 0.0,
    initial_bias: float = 0.0,
    learning_rate: float = 0.5,
    epochs: int = 100,
) -> dict[str, float | list[float]]:
    """Train one sigmoid neuron using batch gradient descent and MSE."""
    if not examples:
        raise ValueError("examples must not be empty")
    if learning_rate <= 0:
        raise ValueError("learning_rate must be positive")
    if epochs < 0:
        raise ValueError("epochs cannot be negative")

    weight = float(initial_weight)
    bias = float(initial_bias)
    loss_history: list[float] = []

    for _ in range(epochs):
        total_weight_gradient = 0.0
        total_bias_gradient = 0.0
        total_loss = 0.0

        for input_value, target in examples:
            result = backward(input_value, target, weight, bias)
            total_weight_gradient += result["d_loss_d_weight"]
            total_bias_gradient += result["d_loss_d_bias"]
            total_loss += result["loss"]

        count = len(examples)
        mean_weight_gradient = total_weight_gradient / count
        mean_bias_gradient = total_bias_gradient / count
        mean_loss = total_loss / count
        loss_history.append(mean_loss)

        weight -= learning_rate * mean_weight_gradient
        bias -= learning_rate * mean_bias_gradient

    return {
        "weight": weight,
        "bias": bias,
        "loss_history": loss_history,
    }


def main() -> None:
    x = 2.0
    target = 1.0
    weight = 0.5
    bias = 0.0

    result = backward(x, target, weight, bias)

    print("MASTER BRAIN AI — Single-Neuron Backpropagation")
    print(f"Input: {x}, target: {target}, weight: {weight}, bias: {bias}")
    for name, value in result.items():
        print(f"{name}: {value:.8f}")

    training_data = [(0.0, 0.0), (1.0, 1.0)]
    trained = train(training_data, epochs=100)
    print("\nTraining demonstration")
    print(f"Final weight: {trained['weight']:.6f}")
    print(f"Final bias: {trained['bias']:.6f}")
    print(f"Initial recorded loss: {trained['loss_history'][0]:.6f}")
    print(f"Final recorded loss: {trained['loss_history'][-1]:.6f}")


if __name__ == "__main__":
    main()
