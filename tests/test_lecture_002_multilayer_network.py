"""Tests for Lecture 002 Part 5 multi-layer network."""
import unittest

import numpy as np

from examples.lecture_002.multilayer_network import (
    backward,
    forward,
    mean_squared_error,
    train,
)


class MultiLayerNetworkTests(unittest.TestCase):
    def setUp(self):
        self.inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
        self.targets = np.array([[0], [1], [1], [1]], dtype=float)
        self.w1 = np.array([[0.10, -0.20], [0.15, 0.25]], dtype=float)
        self.b1 = np.zeros((1, 2), dtype=float)
        self.w2 = np.array([[0.30], [-0.35]], dtype=float)
        self.b2 = np.zeros((1, 1), dtype=float)

    def test_forward_shapes(self):
        result = forward(self.inputs, self.w1, self.b1, self.w2, self.b2)
        self.assertEqual(result["activation_1"].shape, (4, 2))
        self.assertEqual(result["prediction"].shape, (4, 1))

    def test_loss_zero_for_exact_predictions(self):
        self.assertEqual(mean_squared_error(np.array([[0.0], [1.0]]), np.array([[0.0], [1.0]])), 0.0)

    def test_backprop_weight_gradient_matches_finite_difference(self):
        cache = forward(self.inputs, self.w1, self.b1, self.w2, self.b2)
        gradients = backward(self.inputs, self.targets, self.w1, self.w2, cache)
        epsilon = 1e-5
        plus = self.w1.copy()
        minus = self.w1.copy()
        plus[0, 0] += epsilon
        minus[0, 0] -= epsilon
        loss_plus = mean_squared_error(
            forward(self.inputs, plus, self.b1, self.w2, self.b2)["prediction"], self.targets
        )
        loss_minus = mean_squared_error(
            forward(self.inputs, minus, self.b1, self.w2, self.b2)["prediction"], self.targets
        )
        numerical = (loss_plus - loss_minus) / (2 * epsilon)
        self.assertAlmostEqual(gradients["weights_1"][0, 0], numerical, places=7)

    def test_training_reduces_loss_on_or_dataset(self):
        result = train(self.inputs, self.targets, learning_rate=1.0, epochs=2000)
        self.assertLess(result["loss_history"][-1], result["loss_history"][0])

    def test_empty_dataset_rejected(self):
        with self.assertRaises(ValueError):
            train(np.empty((0, 2)), np.empty((0, 1)))

    def test_invalid_learning_rate_rejected(self):
        with self.assertRaises(ValueError):
            train(self.inputs, self.targets, learning_rate=0)

    def test_negative_epochs_rejected(self):
        with self.assertRaises(ValueError):
            train(self.inputs, self.targets, epochs=-1)


if __name__ == "__main__":
    unittest.main()
