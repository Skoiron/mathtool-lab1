from calc.arrays import Min_Value, Max_Value

METHODS = {}


def not_in_order(a, b, descending):
    if descending:
        return a < b
    return a > b


def bubble_sort(values, descending=False):
    for i in range(len(values) - 1):
        for j in range(len(values) - 1 - i):
            if not_in_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]


METHODS["bubble"] = bubble_sort


def selection_sort(values, descending=False):
    for i in range(len(values) - 1):
        best = i
        for j in range(i + 1, len(values)):
            if not_in_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


METHODS["selection"] = selection_sort


def insertion_sort(values, descending=False):
    for i in range(1, len(values)):
        current = values[i]
        j = i - 1
        while j >= 0 and not_in_order(values[j], current, descending):
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = current


METHODS["insertion"] = insertion_sort


def counting_sort(values, descending=False):
    counts = [0] * (Max_Value - Min_Value + 1)
    for value in values:
        counts[value - Min_Value] += 1
    index = 0
    if descending:
        for i in range(len(counts) - 1, -1, -1):
            for _ in range(counts[i]):
                values[index] = i + Min_Value
                index += 1
    else:
        for i in range(len(counts)):
            for _ in range(counts[i]):
                values[index] = i + Min_Value
                index += 1


METHODS["counting"] = counting_sort
