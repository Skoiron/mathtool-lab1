"""Модульные тесты сортировок."""

import unittest

from calc.sorting import METHODS


class SortingTests(unittest.TestCase):
    def check(self, original, descending=False):
        """Проверяет все методы на одном наборе данных."""
        expected = sorted(original, reverse=descending)
        for name, method in METHODS.items():
            with self.subTest(method=name, descending=descending, data=original):
                values = original[:]
                result = method(values, descending)
                self.assertIsNone(result)
                self.assertEqual(values, expected)

    def test_all_methods_registered(self):
        self.assertEqual(
            sorted(METHODS.keys()),
            ["bubble", "counting", "heap", "insertion", "merge", "quick", "selection"],
        )

    def test_single_element(self):
        for descending in (False, True):
            self.check([5], descending)

    def test_two_elements(self):
        for descending in (False, True):
            self.check([3, 1], descending)
            self.check([1, 3], descending)

    def test_five_elements(self):
        for descending in (False, True):
            self.check([24, -76, 81, 43, -5], descending)

    def test_duplicates(self):
        for descending in (False, True):
            self.check([4, 1, 4, 2, 4, 1], descending)

    def test_all_equal(self):
        for descending in (False, True):
            self.check([7, 7, 7, 7, 7], descending)

    def test_already_sorted(self):
        for descending in (False, True):
            self.check([-5, -1, 0, 2, 9], descending)

    def test_reversed(self):
        for descending in (False, True):
            self.check([9, 2, 0, -1, -5], descending)

    def test_extremes(self):
        for descending in (False, True):
            self.check([-100, 100, 0, -100, 100], descending)

    def test_empty_list(self):
        for descending in (False, True):
            self.check([], descending)

    def test_bigger_random_list(self):
        import random

        rng = random.Random(2026)
        original = [rng.randint(-100, 100) for _ in range(200)]
        for descending in (False, True):
            self.check(original, descending)


if __name__ == "__main__":
    unittest.main()
