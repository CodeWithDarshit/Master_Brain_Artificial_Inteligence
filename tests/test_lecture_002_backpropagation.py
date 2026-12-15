import unittest

from examples.lecture_002.backpropagation_single_neuron import (
    backward,
    forward,
    sigmoid,
    squared_error,
    train,
)


class TestSingleNeuronBackpropagation(unittest.TestCase):
    def test_sigmoid_at_zero(self):
        self.assertAlmostEqual(sigmoid(0.0), 0.5)

    def test_forward(self):
        z, prediction = forward(2.0, 0.5, 0.0)
        self.assertAlmostEqual(z, 1.0)
        self.assertAlmostEqual(prediction, sigmoid(1.0))

    def test_loss(self):
        self.assertAlmostEqual(squared_error(0.8, 1.0), 0.04)

    def test_analytical_weight_gradient_matches_finite_difference(self):
        x, target, weight, bias = 2.0, 1.0, 0.5, 0.0
        analytical = backward(x, target, weight, bias)["d_loss_d_weight"]
        epsilon = 1e-6

        _, pred_plus = forward(x, weight + epsilon, bias)
        _, pred_minus = forward(x, weight - epsilon, bias)
        numeric = (
            squared_error(pred_plus, target)
            - squared_error(pred_minus, target)
        ) / (2 * epsilon)

        self.assertAlmostEqual(analytical, numeric, places=6)

    def test_analytical_bias_gradient_matches_finite_difference(self):
        x, target, weight, bias = 2.0, 1.0, 0.5, 0.0
        analytical = backward(x, target, weight, bias)["d_loss_d_bias"]
        epsilon = 1e-6

        _, pred_plus = forward(x, weight, bias + epsilon)
        _, pred_minus = forward(x, weight, bias - epsilon)
        numeric = (
            squared_error(pred_plus, target)
            - squared_error(pred_minus, target)
        ) / (2 * epsilon)

        self.assertAlmostEqual(analytical, numeric, places=6)

    def test_training_records_loss(self):
        result = train([(0.0, 0.0), (1.0, 1.0)], epochs=10)
        self.assertEqual(len(result["loss_history"]), 10)

    def test_training_rejects_empty_dataset(self):
        with self.assertRaises(ValueError):
            train([])

    def test_training_rejects_invalid_learning_rate(self):
        with self.assertRaises(ValueError):
            train([(0.0, 0.0)], learning_rate=0.0)


if __name__ == "__main__":
    unittest.main()
