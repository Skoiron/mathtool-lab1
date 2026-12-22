from calc.arrays import MIN_VALUE, MAX_VALUE

METHODS = {}


def not_in_order(a, b, descending):
    if descending:
        return a < b
    return a > b


def before(a, b, descending):
    return not_in_order(b, a, descending)


def bubble_sort(values, descending=False):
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


def selection_sort(values, descending=False):
    n = len(values)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if not_in_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


METHODS["selection"] = selection_sort


def insertion_sort(values, descending=False):
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        while j > 0 and not_in_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


METHODS["insertion"] = insertion_sort


def counting_sort(values, descending=False):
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


def quick_sort(values, descending=False):

    def sort_part(left, right):
        while left < right:
            pivot = values[(left + right) // 2]

            i = left
            j = right

            while i <= j:

                while not_in_order(pivot, values[i], descending):
                    i += 1

                while not_in_order(values[j], pivot, descending):
                    j -= 1

                if i <= j:
                    values[i], values[j] = values[j], values[i]
                    i += 1
                    j -= 1

            if j - left < right - i:
                if left < j:
                    sort_part(left, j)

                left = i

            else:
                if i < right:
                    sort_part(i, right)

                right = j

    sort_part(0, len(values) - 1)


METHODS["quick"] = quick_sort


def merge_sort(values, descending=False):
    if len(values) <= 1:
        return

    middle = len(values) // 2

    left = values[:middle]
    right = values[middle:]

    merge_sort(left, descending)
    merge_sort(right, descending)

    i = 0
    j = 0
    merged = []

    while i < len(left) and j < len(right):
        if not_in_order(left[i], right[j], descending):
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1

    while i < len(left):
        merged.append(left[i])
        i += 1

    while j < len(right):
        merged.append(right[j])
        j += 1

    values[:] = merged


METHODS["merge"] = merge_sort


def heap_sort(values, descending=False):
    n = len(values)

    def sift(root, size):
        while True:
            best = root
            left = 2 * root + 1
            right = 2 * root + 2

            if left < size:
                if descending:
                    if values[left] < values[best]:
                        best = left
                else:
                    if values[left] > values[best]:
                        best = left

            if right < size:
                if descending:
                    if values[right] < values[best]:
                        best = right
                else:
                    if values[right] > values[best]:
                        best = right

            if best == root:
                return

            values[root], values[best] = values[best], values[root]
            root = best

    for i in range(n // 2 - 1, -1, -1):
        sift(i, n)

    for i in range(n - 1, 0, -1):
        values[0], values[i] = values[i], values[0]
        sift(0, i)


METHODS["heap"] = heap_sort
