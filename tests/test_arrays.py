"""Модульные тесты перемешивания."""

import unittest

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_empty_list(self):
        values = []
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [])

    def test_single_element(self):
        values = [7]
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [7])

    def test_all_equal(self):
        values = [3, 3, 3, 3]
        shuffle(values, seed=1)
        self.assertEqual(values, [3, 3, 3, 3])

    def test_duplicates_count(self):
        """Состав и число повторов сохраняются."""
        original = [1, 1, 2, 3, 3, 3, -4]
        values = original[:]
        shuffle(values, seed=7)
        self.assertEqual(len(values), len(original))
        self.assertCountEqual(values, original)
        self.assertEqual(sorted(values), sorted(original))

    def test_reproducible(self):
        """Две копии одного списка при одинаковом seed дают один результат."""
        original = [5, -2, 0, 9, 4, 4, -7, 1]
        first = original[:]
        second = original[:]
        shuffle(first, seed=42)
        shuffle(second, seed=42)
        self.assertEqual(first, second)

    def test_returns_none(self):
        self.assertIsNone(shuffle([3, 1, 2], seed=None))

    def test_modifies_in_place(self):
        """Функция меняет переданный список, а не создаёт новый."""
        values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        result = values
        shuffle(values, seed=3)
        self.assertIs(result, values)
        self.assertEqual(sorted(values), list(range(1, 11)))


if __name__ == "__main__":
    unittest.main()
