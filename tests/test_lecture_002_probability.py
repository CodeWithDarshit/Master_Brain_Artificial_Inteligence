import math
import unittest

from examples.lecture_002.probability_information import (
    bayes_posterior,
    conditional_probability,
    cross_entropy,
    entropy,
    expected_value,
    kl_divergence,
    variance,
)


class TestLecture002Probability(unittest.TestCase):
    def test_conditional_probability(self):
        self.assertAlmostEqual(conditional_probability(0.2, 0.4), 0.5)

    def test_conditional_probability_rejects_zero_condition(self):
        with self.assertRaises(ValueError):
            conditional_probability(0.0, 0.0)

    def test_bayes_sensor_example(self):
        self.assertAlmostEqual(bayes_posterior(0.10, 0.90, 0.20), 1 / 3)

    def test_expected_value_of_fair_die(self):
        self.assertAlmostEqual(expected_value([1, 2, 3, 4, 5, 6], [1 / 6] * 6), 3.5)

    def test_variance_of_fair_die(self):
        self.assertAlmostEqual(variance([1, 2, 3, 4, 5, 6], [1 / 6] * 6), 35 / 12)

    def test_entropy_of_fair_coin(self):
        self.assertAlmostEqual(entropy([0.5, 0.5]), 1.0)

    def test_entropy_of_certain_event(self):
        self.assertAlmostEqual(entropy([1.0, 0.0]), 0.0)

    def test_entropy_rejects_invalid_distribution(self):
        with self.assertRaises(ValueError):
            entropy([0.2, 0.2])

    def test_cross_entropy_is_finite_for_positive_probabilities(self):
        self.assertTrue(math.isfinite(cross_entropy([0.8, 0.2], [0.7, 0.3])))

    def test_cross_entropy_ignores_zero_target_probability(self):
        self.assertAlmostEqual(cross_entropy([1.0, 0.0], [0.8, 0.2]), -math.log(0.8))

    def test_kl_divergence_nonnegative(self):
        self.assertGreaterEqual(kl_divergence([0.8, 0.2], [0.7, 0.3]), 0.0)

    def test_kl_divergence_of_identical_distributions_is_zero(self):
        self.assertAlmostEqual(kl_divergence([0.2, 0.8], [0.2, 0.8]), 0.0)


if __name__ == "__main__":
    unittest.main()
