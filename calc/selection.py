"""Поиск k-й порядковой статистики: разбиение Ломуто и quickselect."""

import random


def partition(values, left, right, rng):
    """Разбиение Ломуто со случайным опорным элементом.

    Опорный элемент переносится в конец, затем слева собираются значения
    не больше опорного. Возвращает окончательную позицию опорного: слева
    от неё значения не больше опорного, справа — строго больше.
    """
    q = rng.randint(left, right)
    values[q], values[right] = values[right], values[q]
    pivot = values[right]
    i = left
    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1
    values[i], values[right] = values[right], values[i]
    return i


def statistic(values, k, seed=None):
    """Возвращает k-ю порядковую статистику (k начинается с 1).

    Полная сортировка не выполняется: поиск продолжается только в той
    части, где находится нужная позиция. Порядок элементов переданного
    списка при этом меняется.
    """
    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError("номер статистики должен быть целым числом")
    if not 1 <= k <= len(values):
        raise ValueError(f"номер статистики вне диапазона 1..{len(values)}")

    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1

    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        if target < p:
            right = p - 1
        else:
            left = p + 1

    return values[left]
