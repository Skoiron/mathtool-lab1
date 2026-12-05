"""Модульные тесты двоичного поиска и проверки упорядоченности."""

import unittest

from calc.arrays import binary_search, check_sorted


class BinarySearchTests(unittest.TestCase):
    def test_found(self):
        values = [-76, -5, 24, 43, 81]
        index = binary_search(values, 43)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 43)

    def test_first_element(self):
        """Индекс 0 — корректный результат, а не отсутствие."""
        values = [-76, -5, 24, 43, 81]
        self.assertEqual(binary_search(values, -76), 0)

    def test_last_element(self):
        values = [-76, -5, 24, 43, 81]
        self.assertEqual(binary_search(values, 81), 4)

    def test_not_found(self):
        values = [-76, -5, 24, 43, 81]
        self.assertIsNone(binary_search(values, 15))

    def test_single_element_found(self):
        self.assertEqual(binary_search([7], 7), 0)

    def test_single_element_not_found(self):
        self.assertIsNone(binary_search([7], 8))

    def test_duplicates_any_index(self):
        """При повторах допустимо любое вхождение."""
        values = [1, 2, 2, 2, 5]
        index = binary_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

    def test_empty_list(self):
        self.assertIsNone(binary_search([], 5))


class CheckSortedTests(unittest.TestCase):
    def test_sorted_passes(self):
        check_sorted([-76, -5, 24, 43, 81])

    def test_equal_values_pass(self):
        check_sorted([1, 1, 1])

    def test_single_element_passes(self):
        check_sorted([5])

    def test_unsorted_raises(self):
        with self.assertRaises(ValueError):
            check_sorted([24, -76, 81, 43, -5])


if __name__ == "__main__":
    unittest.main()
