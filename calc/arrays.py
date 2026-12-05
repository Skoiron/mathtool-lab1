"""Массивы: константы, генерация, проверки, двоичный поиск, перемешивание."""

import random

# Пределы из постановки задачи лабораторных работ № 3 и № 5
MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1000000
MAX_SEARCH = 1000


def generate_array(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создаёт список из count случайных целых чисел от low до high включительно."""
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values


def check_fill(count, low, high):
    """Проверяет параметры команды fill."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    if not MIN_VALUE <= low <= MAX_VALUE:
        raise ValueError(f"нижняя граница вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    if not MIN_VALUE <= high <= MAX_VALUE:
        raise ValueError(f"верхняя граница вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    if low > high:
        raise ValueError("нижняя граница больше верхней")


def check_array(values):
    """Проверяет количество и диапазон значений готового массива."""
    if not 1 <= len(values) <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(
                f"значение {value} вне диапазона {MIN_VALUE}..{MAX_VALUE}"
            )


def binary_search(values, target):
    """Двоичный поиск в массиве, упорядоченном по возрастанию.

    Возвращает индекс найденного элемента (с нуля) или None.
    """
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return None


def check_sorted(values):
    """Проверяет, что массив упорядочен по возрастанию."""
    for i in range(1, len(values)):
        if values[i] < values[i - 1]:
            raise ValueError("массив не упорядочен по возрастанию")


def shuffle(values, seed=None):
    """Перемешивание Фишера–Йетса.

    Изменяет переданный список на месте и возвращает None.
    Для каждой позиции i выбирается случайный индекс j из ещё не
    закреплённой части 0..i, после чего элементы меняются местами.
    """
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]
