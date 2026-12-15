import unittest

from examples.lecture_002.calculus_gradient_descent import (
    gradient_descent,
    loss,
    loss_derivative,
)


class TestGradientDescent(unittest.TestCase):
    def test_loss_at_target_is_zero(self):
        self.assertEqual(loss(5.0, 5.0), 0.0)

    def test_loss_derivative(self):
        self.assertEqual(loss_derivative(2.0, 5.0), -6.0)

    def test_gradient_descent_reduces_loss(self):
        history = gradient_descent(0.0, 0.1, 10, 5.0)
        self.assertLess(
            loss(history[-1]["updated_parameter"], 5.0),
            loss(0.0, 5.0),
        )

    def test_zero_steps_returns_empty_history(self):
        self.assertEqual(gradient_descent(0.0, 0.1, 0), [])

    def test_non_positive_learning_rate_rejected(self):
        with self.assertRaises(ValueError):
            gradient_descent(0.0, 0.0, 10)

    def test_negative_steps_rejected(self):
        with self.assertRaises(ValueError):
            gradient_descent(0.0, 0.1, -1)


if __name__ == "__main__":
    unittest.main()
