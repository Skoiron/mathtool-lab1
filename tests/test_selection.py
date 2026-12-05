"""Модульные тесты поиска k-й порядковой статистики."""

import unittest

from calc.selection import partition, statistic


class StatisticTests(unittest.TestCase):
    def test_example_from_task(self):
        """Массив 12 71 35 80 61 50 87 11 20: k = 1, 4, 9."""
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(original[:], 1, seed=1), 11)
        self.assertEqual(statistic(original[:], 4, seed=1), 35)
        self.assertEqual(statistic(original[:], 9, seed=1), 87)

    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_invalid_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)

    def test_single_element(self):
        self.assertEqual(statistic([7], 1, seed=1), 7)

    def test_two_elements(self):
        self.assertEqual(statistic([9, 3], 1, seed=1), 3)
        self.assertEqual(statistic([9, 3], 2, seed=1), 9)

    def test_sorted_and_reversed(self):
        ordered = [1, 2, 3, 4, 5]
        reversed_values = [5, 4, 3, 2, 1]
        for k in range(1, 6):
            self.assertEqual(statistic(ordered[:], k, seed=1), k)
            self.assertEqual(statistic(reversed_values[:], k, seed=1), k)

    def test_negative_values(self):
        values = [-5, -1, -9, 0, 3]
        self.assertEqual(statistic(values, 1, seed=1), -9)
        self.assertEqual(statistic(values, 3, seed=1), -1)
        self.assertEqual(statistic(values, 5, seed=1), 3)

    def test_all_equal(self):
        values = [4, 4, 4, 4]
        for k in range(1, 5):
            self.assertEqual(statistic(values[:], k, seed=1), 4)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_negative_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], -1)

    def test_rank_too_big(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 4)

    def test_float_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 1.5)

    def test_bool_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], True)

    def test_all_ranks(self):
        """Все допустимые k на небольшом массиве с повторами."""
        original = [5, -1, 2, 2]
        expected = sorted(original)
        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original[:]
                result = statistic(values, k, seed=1)
                self.assertEqual(result, expected[k - 1])
                # состав списка сохраняется, порядок может измениться
                self.assertEqual(sorted(values), expected)

    def test_all_ranks_several_seeds(self):
        """Все допустимые k при нескольких значениях seed."""
        original = [8, 3, -2, 3, 0, 15]
        expected = sorted(original)
        for seed in (None, 0, 1, 42):
            for k in range(1, len(original) + 1):
                with self.subTest(seed=seed, k=k):
                    values = original[:]
                    self.assertEqual(statistic(values, k, seed=seed), expected[k - 1])
                    self.assertEqual(sorted(values), expected)


class PartitionTests(unittest.TestCase):
    def test_pivot_position(self):
        """Слева от позиции опорного значения не больше, справа — больше."""
        import random

        values = [5, 3, 8, 1, 9, 2, 7]
        p = partition(values, 0, len(values) - 1, random.Random(1))
        pivot = values[p]
        for value in values[:p]:
            self.assertLessEqual(value, pivot)
        for value in values[p + 1:]:
            self.assertGreater(value, pivot)

    def test_composition_kept(self):
        import random

        values = [4, -1, 4, 0, 7, -3]
        original = sorted(values)
        partition(values, 0, len(values) - 1, random.Random(5))
        self.assertEqual(sorted(values), original)


if __name__ == "__main__":
    unittest.main()
