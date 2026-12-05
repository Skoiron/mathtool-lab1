"""Сортировки: пузырьком, выбором, вставками, подсчётом, быстрая,
слиянием и пирамидальная."""

from calc.arrays import MIN_VALUE, MAX_VALUE

# Таблица реализованных сортировок: имя из командной строки -> функция
METHODS = {}


def not_in_order(a, b, descending):
    """Истина, если a должно стоять после b (нарушает порядок)."""
    if descending:
        return a < b
    return a > b


def before(a, b, descending):
    """Истина, если a должно стоять раньше b в результате.

    Сравнение строгое: равные значения не стоят раньше друг друга.
    Это функция not_in_order с переставленными аргументами.
    """
    return not_in_order(b, a, descending)


# ---------------------------------------------------------------- сортировка
# пузырьком
def bubble_sort(values, descending=False):
    """Сортировка пузырьком. Изменяет список на месте, возвращает None."""
    n = len(values)
    for i in range(n - 1):
        были_обмены = False
        for j in range(n - 1 - i):
            if not_in_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                были_обмены = True
        if not были_обмены:
            break


METHODS["bubble"] = bubble_sort


# ---------------------------------------------------------------- сортировка
# выбором
def selection_sort(values, descending=False):
    """Сортировка выбором. Изменяет список на месте, возвращает None."""
    n = len(values)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if not_in_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


METHODS["selection"] = selection_sort


# ---------------------------------------------------------------- сортировка
# вставками
def insertion_sort(values, descending=False):
    """Сортировка вставками. Изменяет список на месте, возвращает None."""
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        while j > 0 and not_in_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


METHODS["insertion"] = insertion_sort


# ---------------------------------------------------------------- сортировка
# подсчётом
def counting_sort(values, descending=False):
    """Сортировка подсчётом. Изменяет список на месте, возвращает None.

    Размер таблицы счётчиков и смещение вычисляются из пределов
    MIN_VALUE и MAX_VALUE, а не из фактических значений массива.
    """
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1

    numbers = range(len(counts))
    if descending:
        numbers = reversed(numbers)

    index = 0
    for number in numbers:
        for _ in range(counts[number]):
            values[index] = number + MIN_VALUE
            index += 1


METHODS["counting"] = counting_sort


# ---------------------------------------------------------------- быстрая
# сортировка Хоара
def _quick_order(values, left, right, descending):
    """Упорядочивает часть списка от left до right включительно."""
    while left < right:
        pivot = values[(left + right) // 2]
        i = left
        j = right
        while i <= j:
            while before(values[i], pivot, descending):
                i += 1
            while before(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1
        # Рекурсивно обрабатывается только меньшая часть, большая —
        # повторным разбиением в цикле. Так глубина стека остаётся O(log n).
        if j - left < right - i:
            _quick_order(values, left, j, descending)
            left = i
        else:
            _quick_order(values, i, right, descending)
            right = j


def quick_sort(values, descending=False):
    """Быстрая сортировка Хоара. Изменяет список на месте, возвращает None."""
    if len(values) > 1:
        _quick_order(values, 0, len(values) - 1, descending)


METHODS["quick"] = quick_sort


# ---------------------------------------------------------------- слиянием
def _merge(values, left, middle, right, descending):
    """Сливает две упорядоченные части left..middle и middle+1..right."""
    result = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        if before(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1
    result.extend(values[i:middle + 1])
    result.extend(values[j:right + 1])
    values[left:right + 1] = result


def _merge_order(values, left, right, descending):
    """Рекурсивно упорядочивает часть списка от left до right."""
    if left >= right:
        return
    middle = (left + right) // 2
    _merge_order(values, left, middle, descending)
    _merge_order(values, middle + 1, right, descending)
    _merge(values, left, middle, right, descending)


def merge_sort(values, descending=False):
    """Сортировка слиянием. Изменяет список на месте, возвращает None."""
    if len(values) > 1:
        _merge_order(values, 0, len(values) - 1, descending)


METHODS["merge"] = merge_sort


# ---------------------------------------------------------------- пирамидальная
def _sift_down(values, i, size, descending):
    """Просеивает элемент i вниз по куче размера size."""
    while True:
        selected = i
        for c in (2 * i + 1, 2 * i + 2):
            if c < size and before(values[selected], values[c], descending):
                selected = c
        if selected == i:
            return
        values[i], values[selected] = values[selected], values[i]
        i = selected


def heap_sort(values, descending=False):
    """Пирамидальная сортировка. Изменяет список на месте, возвращает None."""
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(values, i, n, descending)
    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        _sift_down(values, 0, end, descending)


METHODS["heap"] = heap_sort
