import unittest

from calc.selection import statistic
from calc.arrays import shuffle


class SelectionTests(unittest.TestCase):

    def test_first_element(self):
        values = [5, 2, 8, 1, 3]
        self.assertEqual(statistic(values, 1), 1)

    def test_middle_element(self):
        values = [5, 2, 8, 1, 3]
        self.assertEqual(statistic(values, 3), 3)

    def test_last_element(self):
        values = [5, 2, 8, 1, 3]
        self.assertEqual(statistic(values, 5), 8)

    def test_duplicates(self):
        values = [4, 1, 4, 2, 4]
        self.assertEqual(statistic(values, 3), 4)

    def test_single_element(self):
        values = [7]
        self.assertEqual(statistic(values, 1), 7)

    def test_invalid_rank(self):
        values = [1, 2, 3]

        with self.assertRaises(ValueError):
            statistic(values, 0)

        with self.assertRaises(ValueError):
            statistic(values, 4)

    def test_shuffle_preserves_elements(self):
        values = [1, 2, 3, 4, 5]
        original = sorted(values)

        shuffle(values, seed=42)

        self.assertEqual(sorted(values), original)

    def test_shuffle_with_seed(self):
        values1 = [1, 2, 3, 4, 5]
        values2 = [1, 2, 3, 4, 5]

        shuffle(values1, seed=42)
        shuffle(values2, seed=42)

        self.assertEqual(values1, values2)


if __name__ == "__main__":
    unittest.main()