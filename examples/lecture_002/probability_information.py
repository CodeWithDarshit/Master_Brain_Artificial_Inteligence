"""Lecture 002 Part 2: probability and information theory teaching toolkit.

Uses only the Python standard library. This is not a clinical tool or a trained AI model.
"""
from __future__ import annotations

import math
from typing import Sequence


def _validate_distribution(probabilities: Sequence[float], name: str = "distribution") -> None:
    if not probabilities:
        raise ValueError(f"{name} must not be empty.")
    if any(not math.isfinite(p) or p < 0.0 or p > 1.0 for p in probabilities):
        raise ValueError(f"Every value in {name} must be finite and between 0 and 1.")
    if not math.isclose(sum(probabilities), 1.0, rel_tol=0.0, abs_tol=1e-12):
        raise ValueError(f"Values in {name} must sum to 1.")


def conditional_probability(intersection_probability: float, condition_probability: float) -> float:
    """Calculate P(A|B) from P(A and B) and P(B)."""
    if not 0 <= intersection_probability <= 1 or not 0 <= condition_probability <= 1:
        raise ValueError("Probabilities must be between 0 and 1.")
    if condition_probability == 0:
        raise ValueError("P(B) must be greater than zero.")
    if intersection_probability > condition_probability:
        raise ValueError("P(A and B) cannot exceed P(B).")
    return intersection_probability / condition_probability


def bayes_posterior(prior: float, likelihood: float, false_positive_rate: float) -> float:
    """Calculate P(H|E) for a binary hypothesis and binary evidence."""
    for value in (prior, likelihood, false_positive_rate):
        if not math.isfinite(value) or not 0 <= value <= 1:
            raise ValueError("All inputs must be probabilities between 0 and 1.")
    evidence = likelihood * prior + false_positive_rate * (1 - prior)
    if evidence == 0:
        raise ValueError("The evidence has zero probability under this model.")
    return likelihood * prior / evidence


def expected_value(values: Sequence[float], probabilities: Sequence[float]) -> float:
    if len(values) != len(probabilities):
        raise ValueError("Values and probabilities must have equal length.")
    _validate_distribution(probabilities)
    return sum(x * p for x, p in zip(values, probabilities))


def variance(values: Sequence[float], probabilities: Sequence[float]) -> float:
    mean = expected_value(values, probabilities)
    return sum(((x - mean) ** 2) * p for x, p in zip(values, probabilities))


def entropy(probabilities: Sequence[float]) -> float:
    """Shannon entropy in bits."""
    _validate_distribution(probabilities)
    return -sum(p * math.log2(p) for p in probabilities if p > 0)


def cross_entropy(target: Sequence[float], prediction: Sequence[float]) -> float:
    """Cross-entropy in nats; returns infinity if q=0 where p>0."""
    if len(target) != len(prediction):
        raise ValueError("Target and prediction must have equal length.")
    _validate_distribution(target, "target")
    _validate_distribution(prediction, "prediction")
    total = 0.0
    for p, q in zip(target, prediction):
        if p > 0 and q == 0:
            return math.inf
        if p > 0:
            total -= p * math.log(q)
    return total


def kl_divergence(target: Sequence[float], prediction: Sequence[float]) -> float:
    """KL(target || prediction), in nats."""
    if len(target) != len(prediction):
        raise ValueError("Target and prediction must have equal length.")
    _validate_distribution(target, "target")
    _validate_distribution(prediction, "prediction")
    total = 0.0
    for p, q in zip(target, prediction):
        if p > 0 and q == 0:
            return math.inf
        if p > 0:
            total += p * math.log(p / q)
    # Remove tiny negative floating-point residue for identical/near-identical inputs.
    return max(0.0, total)


def main() -> None:
    print("MASTER BRAIN AI — Lecture 002 Part 2")
    print(f"P(A|B), given P(A and B)=0.2 and P(B)=0.4: {conditional_probability(0.2, 0.4):.3f}")
    posterior = bayes_posterior(0.10, 0.90, 0.20)
    print(f"Hypothetical sensor posterior: {posterior:.4%}")
    values = [1, 2, 3, 4, 5, 6]
    probabilities = [1 / 6] * 6
    print(f"Fair-die expected value: {expected_value(values, probabilities):.3f}")
    print(f"Fair-die variance: {variance(values, probabilities):.3f}")
    print(f"Fair-coin entropy: {entropy([0.5, 0.5]):.3f} bits")
    print(f"Certain-outcome entropy: {entropy([1.0, 0.0]):.3f} bits")
    print(f"Cross-entropy: {cross_entropy([0.8, 0.2], [0.7, 0.3]):.3f} nats")
    print(f"KL divergence: {kl_divergence([0.8, 0.2], [0.7, 0.3]):.3f} nats")
    print("Teaching demonstration only; not a diagnostic or deployed AI system.")


if __name__ == "__main__":
    main()
