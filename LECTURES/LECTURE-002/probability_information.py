"""Lecture 002 Part 2: probability and information theory.

Standard-library-only teaching code. No model is trained here.
"""

from __future__ import annotations

import math
from typing import Mapping, Sequence


def validate_probability(p: float) -> None:
    if not 0.0 <= p <= 1.0:
        raise ValueError("Probability must be between 0 and 1.")


def conditional_probability(joint: float, condition: float) -> float:
    validate_probability(joint)
    validate_probability(condition)
    if condition == 0:
        raise ValueError("Conditioning event must have positive probability.")
    if joint > condition:
        raise ValueError("Joint probability cannot exceed either event probability.")
    return joint / condition


def bayes_posterior(prior: float, likelihood: float, false_positive_rate: float) -> float:
    for value in (prior, likelihood, false_positive_rate):
        validate_probability(value)
    evidence = likelihood * prior + false_positive_rate * (1.0 - prior)
    if evidence == 0:
        raise ValueError("Evidence probability is zero; posterior is undefined.")
    return likelihood * prior / evidence


def validate_distribution(probabilities: Sequence[float], tolerance: float = 1e-9) -> None:
    if not probabilities:
        raise ValueError("Distribution must not be empty.")
    if any(p < 0.0 or p > 1.0 for p in probabilities):
        raise ValueError("Each probability must be between 0 and 1.")
    if not math.isclose(sum(probabilities), 1.0, abs_tol=tolerance):
        raise ValueError("Probabilities must sum to 1.")


def expected_value(values: Sequence[float], probabilities: Sequence[float]) -> float:
    if len(values) != len(probabilities):
        raise ValueError("Values and probabilities must have equal lengths.")
    validate_distribution(probabilities)
    return sum(x * p for x, p in zip(values, probabilities))


def variance(values: Sequence[float], probabilities: Sequence[float]) -> float:
    mean = expected_value(values, probabilities)
    return sum(((x - mean) ** 2) * p for x, p in zip(values, probabilities))


def entropy(probabilities: Sequence[float], base: float = 2.0) -> float:
    validate_distribution(probabilities)
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and not equal to 1.")
    return -sum(p * math.log(p, base) for p in probabilities if p > 0.0)


def cross_entropy(
    target: Sequence[float], predicted: Sequence[float], base: float = math.e
) -> float:
    if len(target) != len(predicted):
        raise ValueError("Target and predicted distributions must have equal lengths.")
    validate_distribution(target)
    validate_distribution(predicted)
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and not equal to 1.")
    if any(p == 0.0 and q > 0.0 for p, q in zip(predicted, target)):
        return math.inf
    total = 0.0
    for p, q in zip(target, predicted):
        if p > 0.0:
            if q == 0.0:
                return math.inf
            total -= p * math.log(q, base)
    return total


def kl_divergence(
    target: Sequence[float], predicted: Sequence[float], base: float = math.e
) -> float:
    if len(target) != len(predicted):
        raise ValueError("Target and predicted distributions must have equal lengths.")
    validate_distribution(target)
    validate_distribution(predicted)
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and not equal to 1.")
    total = 0.0
    for p, q in zip(target, predicted):
        if p > 0.0:
            if q == 0.0:
                return math.inf
            total += p * math.log(p / q, base)
    return total


def main() -> None:
    print("MASTER BRAIN AI — Lecture 002 Part 2")

    posterior = bayes_posterior(
        prior=0.10, likelihood=0.90, false_positive_rate=0.20
    )
    print(f"Bayes posterior for the hypothetical sensor: {posterior:.4f}")

    die_values = [1, 2, 3, 4, 5, 6]
    die_probabilities = [1 / 6] * 6
    print(f"Fair die expected value: {expected_value(die_values, die_probabilities):.4f}")
    print(f"Fair die variance: {variance(die_values, die_probabilities):.4f}")

    fair_coin = [0.5, 0.5]
    certain_coin = [1.0, 0.0]
    print(f"Fair coin entropy: {entropy(fair_coin):.4f} bits")
    print(f"Certain coin entropy: {entropy(certain_coin):.4f} bits")

    target = [0.8, 0.2]
    predicted = [0.7, 0.3]
    print(f"Cross-entropy (nats): {cross_entropy(target, predicted):.4f}")
    print(f"KL divergence (nats): {kl_divergence(target, predicted):.4f}")

    print("Note: these are deterministic teaching calculations, not empirical results.")


if __name__ == "__main__":
    main()
