import unittest

from witness_shape import committed_words


class WitnessShapeTest(unittest.TestCase):
    def test_padding_and_round_depth(self):
        for inputs, depth, expected in [(0, 1, 524288), (511, 1, 524288),
                                        (512, 1, 524288), (513, 1, 1048576),
                                        (512, 24, 16384), (1025, 6, 262144)]:
            with self.subTest(inputs=inputs, depth=depth):
                self.assertEqual(committed_words(inputs, depth), expected)

    def test_invalid_depth_or_unrepresentable_stack(self):
        for inputs, depth in [(-1, 1), (10, 0), (12, 5), (1 << 59, 24)]:
            with self.subTest(inputs=inputs, depth=depth), self.assertRaises(ValueError):
                committed_words(inputs, depth)


if __name__ == "__main__":
    unittest.main()
