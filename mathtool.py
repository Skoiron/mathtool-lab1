import math
import sys
import time
from calc import equation, stats, series, integration, arrays, sorting
from cli import построить_разборщик


def прочитать_массив(input_file):
    if input_file is not None:
        with open(input_file, encoding="utf-8-sig") as handle:
            текст = handle.read()
    else:
        строки = []

        while True:
            try:
                строка = input()
            except EOFError:
                break

            if not строка.strip():
                break

            строки.append(строка)

        текст = " ".join(строки)

    числа = []

    for слово in текст.replace(",", " ").split():
        try:
            числа.append(int(слово))
        except ValueError:
            raise ValueError(f"{слово} не является целым числом")

    arrays.check_array(числа)
    return числа


def записать_массив(values, output_file):
    with open(output_file, "w", encoding="utf-8") as handle:
        handle.write(" ".join(map(str, values)) + "\n")


def обработать_solve(args):
    if (args.a is not None or args.b is not None or args.c is not None) and (
        args.a is None or args.b is None or args.c is None
    ):
        print("ОШИБКА: укажите все три коэффициента либо ни одного", file=sys.stderr)
        return 1

    if args.a is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            print("ОШИБКА: коэффициент не является целым числом", file=sys.stderr)
            return 1
    else:
        a = args.a
        b = args.b
        c = args.c

    try:
        equation.проверить_коэффициенты({"A": a, "B": b, "C": c})
        kind, d, roots = equation.solve(a, b, c)
    except ValueError as error:
        print("ОШИБКА:", error, file=sys.stderr)
        return 1

    if kind == "квадратное":
        print("Уравнение квадратное")
        if d == int(d):
            print("Дискриминант:", int(d))
        else:
            print("Дискриминант:", d)
        if len(roots) == 2:
            print(f"x1 = {roots[0]:.3f}")
            print(f"x2 = {roots[1]:.3f}")
        elif len(roots) == 1:
            print(f"x = {roots[0]:.3f}")
        else:
            print("Действительных корней нет")
    else:
        print("Уравнение линейное")
        print(f"x = {roots[0]:.3f}")

    return 0


def прочитать_числа(источник):
    числа = []

    for строка in источник:
        for слово in строка.split():
            try:
                значение = float(слово)
            except ValueError:
                raise ValueError(f"{слово} не является числом")

            if not math.isfinite(значение):
                raise ValueError(f"{слово} не является конечным числом")

            if abs(значение) > stats.MAX_ABS:
                raise ValueError(f"значение {значение} вне допустимого диапазона")

            числа.append(значение)

    if len(числа) == 0:
        raise ValueError("последовательность пуста")

    if len(числа) > stats.MAX_COUNT:
        raise ValueError(f"количество чисел превышает {stats.MAX_COUNT}")

    return числа


def обработать_stats(args):
    try:
        if args.input is not None:
            with open(args.input, encoding="utf-8-sig") as handle:
                числа = прочитать_числа(handle)
        else:
            числа = []
            while True:
                a = input()
                if len(a) == 0:
                    break
                for i in a.split():
                    числа.append(int(i))

    except OSError:
        print("ОШИБКА: файл не открывается", file=sys.stderr)
        return 1
    except ValueError as error:
        print("ОШИБКА:", error, file=sys.stderr)
        return 1

    for подпись, функция, формат in stats.REPORT:
        значение = функция(числа)
        if значение is None:
            print(f"{подпись}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{подпись}: {значение:{формат}}")

    return 0


def обработать_series(args):
    if args.func not in series.FORMULAS:
        print("ОШИБКА: неизвестный ряд", file=sys.stderr)
        return 1

    слагаемое, формула = series.FORMULAS[args.func]

    if args.terms is not None:
        if not (1 <= args.terms <= series.MAX_TERMS):
            print("ОШИБКА: количество слагаемых вне диапазона", file=sys.stderr)
            return 1
        результат = series.сумма_по_количеству(слагаемое, args.terms)
        количество = args.terms
    else:
        if not (math.isfinite(args.eps) and 0 < args.eps <= series.MAX_EPS):
            print("ОШИБКА: точность вне диапазона", file=sys.stderr)
            return 1
        try:
            результат, количество = series.сумма_по_точности(слагаемое, args.eps)
        except ValueError as error:
            print("ОШИБКА:", error, file=sys.stderr)
            return 1

    print(формула)
    print("Слагаемых:", количество)
    print(f"Сумма ряда: {результат:.{series.DIGITS}f}")
    return 0


def обработать_integrate(args):
    if args.func not in integration.FUNCTIONS:
        print("ОШИБКА: неизвестная функция", file=sys.stderr)
        return 1

    F, формула, low, high, closed = integration.FUNCTIONS[args.func]
    a = args.start
    b = args.to
    шагов = args.steps

    if not (math.isfinite(a) and math.isfinite(b)):
        print("ОШИБКА: пределы должны быть конечными числами", file=sys.stderr)
        return 1
    if a >= b:
        print("ОШИБКА: начальный предел не меньше конечного", file=sys.stderr)
        return 1
    if not (1 <= шагов <= integration.MAX_STEPS):
        print("ОШИБКА: количество шагов вне диапазона", file=sys.stderr)
        return 1

    if closed:
        if a < low or b > high:
            print("ОШИБКА: предел вне промежутка", file=sys.stderr)
            return 1
    else:
        if a <= low or b >= high:
            print("ОШИБКА: предел вне промежутка", file=sys.stderr)
            return 1

    результат = integration.интеграл(F, a, b, шагов)

    print(формула)
    print(f"Значение интеграла: {результат:.4f}")
    return 0


def обработать_fill(args):
    try:
        arrays.check_fill(args.count, args.low, args.high)

        values = arrays.generate_array(args.count, args.low, args.high, args.seed)

        if args.output:
            записать_массив(values, args.output)
            print(f"Создано элементов: {len(values)}")
            print(f"Файл: {args.output}")
        else:
            print(" ".join(map(str, values)))

    except (ValueError, OSError) as error:
        print("ОШИБКА:", error, file=sys.stderr)
        return 1

    return 0


def measure(method, values, descending=False):
    times = []
    result = None

    for _ in range(3):
        test_values = values.copy()

        start = time.perf_counter()
        method(test_values, descending)
        finish = time.perf_counter()

        times.append(finish - start)
        result = test_values

    average = sum(times) / len(times)

    print("Замеры времени:", file=sys.stderr)

    for i, elapsed in enumerate(times, 1):
        print(f"Запуск {i}: {elapsed:.6f} сек.", file=sys.stderr)

    print(f"Среднее время: {average:.6f} сек.", file=sys.stderr)

    return result, average


def обработать_sort(args):
    try:
        values = прочитать_массив(args.input)

        descending = args.order == "desc"
        method = sorting.METHODS[args.method]

        values, average = measure(method, values, descending)

        if args.output:
            записать_массив(values, args.output)
            print("Массив успешно отсортирован")
            print(f"Количество элементов: {len(values)}")
            print(f"Файл: {args.output}")
        else:
            print(" ".join(map(str, values)))

    except (ValueError, OSError) as error:
        print("ОШИБКА:", error, file=sys.stderr)
        return 1

    return 0


def обработать_search(args):
    try:
        if abs(args.value) > arrays.MAX_SEARCH:
            raise ValueError("Искомое число вне допустимого диапазона")

        values = прочитать_массив(args.input)
        arrays.check_sorted(values)

        index = arrays.binary_search(values, args.value)

        if index is None:
            print("Число не найдено", file=sys.stderr)
            return 1

        print(f"Индекс: {index + 1}")

    except (ValueError, OSError) as error:
        print("ОШИБКА:", error, file=sys.stderr)
        return 1

    return 0


def main(argv=None):
    """Точка входа."""
    parser = построить_разборщик()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    try:
        if args.command == "solve":
            return обработать_solve(args)
        if args.command == "stats":
            return обработать_stats(args)
        if args.command == "series":
            return обработать_series(args)
        if args.command == "integrate":
            return обработать_integrate(args)
        if args.command == "fill":
            return обработать_fill(args)
        if args.command == "sort":
            return обработать_sort(args)
        if args.command == "search":
            return обработать_search(args)

    except (ValueError, OSError) as error:
        print("ОШИБКА:", error, file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
