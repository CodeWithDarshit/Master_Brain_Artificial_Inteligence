import unittest

from examples.lecture_002.math_foundations import (
    affine_function,
    artificial_neuron_weighted_sum,
    dot_product,
    matrix_vector_multiply,
)


class TestLecture002Math(unittest.TestCase):
    def test_affine_function(self):
        self.assertEqual(affine_function(4), 9.0)

    def test_dot_product(self):
        self.assertEqual(dot_product([2, 3, 4], [5, 1, 2]), 21)

    def test_dot_product_rejects_different_lengths(self):
        with self.assertRaises(ValueError):
            dot_product([1, 2], [3])

    def test_matrix_vector_multiplication(self):
        self.assertEqual(
            matrix_vector_multiply([[1, 2, 0], [0, 1, 3]], [2, 1, 4]),
            [4, 13],
        )

    def test_matrix_vector_rejects_shape_mismatch(self):
        with self.assertRaises(ValueError):
            matrix_vector_multiply([[1, 2, 3]], [1, 2])

    def test_matrix_vector_rejects_ragged_matrix(self):
        with self.assertRaises(ValueError):
            matrix_vector_multiply([[1, 2], [3]], [1, 2])

    def test_weighted_sum(self):
        result = artificial_neuron_weighted_sum(
            [0.5, 0.2, 0.9], [0.4, -0.3, 0.8], 0.1
        )
        self.assertAlmostEqual(result, 0.78)


if __name__ == "__main__":
    unittest.main()
