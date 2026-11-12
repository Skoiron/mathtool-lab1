import random

Min_Value = -100
Max_Value = 100
Max_Count = 1000000
Max_Search = 1000


def generate_array(count, low, high, seed=None):
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values


def check_fill(count, low, high):
    if not 1 <= count <= Max_Count:
        raise ValueError("Некорректное количество элементов")
    if not Min_Value <= low <= Max_Value:
        raise ValueError("Некорректная нижняя граница")
    if not Min_Value <= high <= Max_Value:
        raise ValueError("Некорректная верхняя граница")
    if low > high:
        raise ValueError("Нижняя граница больше верхней")


def check_array(values):
    if not 1 <= len(values) <= Max_Count:
        raise ValueError("Некорректное количество элементов")
    for value in values:
        if not Min_Value <= value <= Max_Value:
            raise ValueError("Число выходит за допустимые границы")


def binary_search(values, target):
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
    for i in range(1, len(values)):
        if values[i] < values[i - 1]:
            raise ValueError("Массив не отсортирован")
