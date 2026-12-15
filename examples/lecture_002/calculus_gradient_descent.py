"""MASTER BRAIN AI — Lecture 002, Part 3.

A small, dependency-free demonstration of gradient descent on
L(w) = (w - target)^2. This is a teaching simulation, not a neural network.
"""

from __future__ import annotations


def loss(parameter: float, target: float = 5.0) -> float:
    """Return the squared error between parameter and target."""
    return (parameter - target) ** 2


def loss_derivative(parameter: float, target: float = 5.0) -> float:
    """Analytical derivative: d/dw (w - target)^2 = 2(w - target)."""
    return 2.0 * (parameter - target)


def gradient_descent(
    initial_parameter: float,
    learning_rate: float,
    steps: int,
    target: float = 5.0,
) -> list[dict[str, float]]:
    """Run gradient descent and return a trace of every update."""
    if learning_rate <= 0:
        raise ValueError("learning_rate must be positive")
    if steps < 0:
        raise ValueError("steps cannot be negative")

    parameter = float(initial_parameter)
    history = []

    for step in range(steps):
        current_loss = loss(parameter, target)
        gradient = loss_derivative(parameter, target)

        # Move opposite to the gradient to reduce the loss.
        new_parameter = parameter - learning_rate * gradient

        history.append(
            {
                "step": float(step),
                "parameter": parameter,
                "loss": current_loss,
                "gradient": gradient,
                "updated_parameter": new_parameter,
            }
        )
        parameter = new_parameter

    return history


def main() -> None:
    trace = gradient_descent(
        initial_parameter=0.0,
        learning_rate=0.1,
        steps=10,
        target=5.0,
    )

    print("MASTER BRAIN AI — Gradient Descent")
    print("Objective: minimize L(w) = (w - 5)^2")
    print("step | w before | loss | gradient | w after")
    for item in trace:
        print(
            f"{int(item['step']):>4} | "
            f"{item['parameter']:>8.4f} | "
            f"{item['loss']:>8.4f} | "
            f"{item['gradient']:>8.4f} | "
            f"{item['updated_parameter']:>8.4f}"
        )


if __name__ == "__main__":
    main()
