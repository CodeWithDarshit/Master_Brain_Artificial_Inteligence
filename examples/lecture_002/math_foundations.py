"""Lecture 002 practical: elementary mathematics for AI.

This module uses only the Python standard library.
It is a teaching implementation, not a trained neural network.
"""

from __future__ import annotations

from typing import Sequence


def affine_function(x: float, scale: float = 2.0, offset: float = 1.0) -> float:
    """Return scale*x + offset."""
    return scale * x + offset


def dot_product(left: Sequence[float], right: Sequence[float]) -> float:
    """Return the dot product of two equal-length vectors."""
    if len(left) != len(right):
        raise ValueError("Vectors must have the same length.")

    return sum(a * b for a, b in zip(left, right))


def matrix_vector_multiply(
    matrix: Sequence[Sequence[float]], vector: Sequence[float]
) -> list[float]:
    """Multiply a rectangular matrix by a compatible vector."""
    if not matrix:
        raise ValueError("Matrix must contain at least one row.")

    column_count = len(matrix[0])
    if column_count == 0:
        raise ValueError("Matrix rows must not be empty.")

    if any(len(row) != column_count for row in matrix):
        raise ValueError("All matrix rows must have the same length.")

    if column_count != len(vector):
        raise ValueError(
            f"Shape mismatch: matrix has {column_count} columns, "
            f"but vector has length {len(vector)}."
        )

    return [dot_product(row, vector) for row in matrix]


def artificial_neuron_weighted_sum(
    inputs: Sequence[float], weights: Sequence[float], bias: float
) -> float:
    """Compute z = w dot x + b; no activation or learning is performed."""
    return dot_product(weights, inputs) + bias


def main() -> None:
    print("MASTER BRAIN AI — Lecture 002 Practical")

    print("\n1. Scalar function")
    print(f"f(4) = 2*4 + 1 = {affine_function(4)}")

    print("\n2. Vector dot product")
    a = [2, 3, 4]
    b = [5, 1, 2]
    print(f"{a} dot {b} = {dot_product(a, b)}")

    print("\n3. Matrix-vector multiplication")
    matrix = [[1, 2, 0], [0, 1, 3]]
    vector = [2, 1, 4]
    print(f"A x = {matrix_vector_multiply(matrix, vector)}")

    print("\n4. Artificial-neuron weighted sum")
    inputs = [0.5, 0.2, 0.9]
    weights = [0.4, -0.3, 0.8]
    bias = 0.1
    z = artificial_neuron_weighted_sum(inputs, weights, bias)
    print(f"z = w dot x + b = {z:.3f}")

    print("\nNote: this is a deterministic arithmetic demo, not a learning system.")


if __name__ == "__main__":
    main()
