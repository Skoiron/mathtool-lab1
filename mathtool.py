import math
import sys
import time
from calc import equation, stats, series, integration, arrays, sorting, selection
from cli import построить_разборщик


# ------------------------------------------------------------ чтение и запись
def прочитать_массив(input_file):
    """Читает массив целых чисел из файла или стандартного ввода.

    Разделители — пробельные символы и запятые. Ввод с клавиатуры
    завершается пустой строкой или концом потока. Общая функция для
    команд sort, search, select и shuffle.
    """
    if input_file is not None:
        with open(input_file, encoding="utf-8-sig") as handle:
            текст = handle.read()
    else:
        строки = []

        # подсказка направляется в stderr, чтобы не попадать в результаты
        print("Введите числа (пустая строка — конец ввода):", file=sys.stderr)

        while True:
            try:
                строка = input()
            except EOFError:
                break

            if not строка.strip():
                break

            строки.append(строка)

        текст = " ".join(строки)

    # метка порядка байтов в начале текста не является частью числа
    текст = текст.lstrip("\ufeff")

    числа = []

    for слово in текст.replace(",", " ").split():
        try:
            числа.append(int(слово))
        except ValueError:
            raise ValueError(f"{слово} не является целым числом")

    arrays.check_array(числа)
    return числа


def записать_массив(values, output_file):
    """Записывает массив в файл одной строкой через пробел."""
    with open(output_file, "w", encoding="utf-8") as handle:
        handle.write(" ".join(str(value) for value in values) + "\n")


def вывести_массив(values, output_file):
    """Выводит массив на экран или записывает в файл.

    Возвращает True, если результат записан в файл.
    """
    if output_file:
        записать_массив(values, output_file)
        print(f"Записано элементов: {len(values)} в файл {output_file}")
        return True

    print(" ".join(str(value) for value in values))
    return False


def измерить(название, операция, параметры):
    """Выполняет операцию и выводит её время в поток ошибок.

    Список параметров распаковывается при вызове операции.
    """
    начало = time.perf_counter()
    результат = операция(*параметры)
    время = time.perf_counter() - начало

    print(f"Время операции {название}: {время:.6f} с", file=sys.stderr)

    return результат


# ------------------------------------------------------------------ обработчики
def обработать_solve(args):
    """Обработчик команды solve."""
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

    equation.проверить_коэффициенты({"A": a, "B": b, "C": c})
    kind, d, roots = equation.solve(a, b, c)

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
    """Читает вещественные числа из файлового объекта."""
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
    """Обработчик команды stats."""
    if args.input is not None:
        with open(args.input, encoding="utf-8-sig") as handle:
            числа = прочитать_числа(handle)
    else:
        числа = прочитать_числа(sys.stdin)

    for подпись, функция, формат in stats.REPORT:
        значение = функция(числа)
        if значение is None:
            print(f"{подпись}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{подпись}: {значение:{формат}}")

    return 0


def обработать_series(args):
    """Обработчик команды series."""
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
        результат, количество = series.сумма_по_точности(слагаемое, args.eps)

    print(формула)
    print("Слагаемых:", количество)
    print(f"Сумма ряда: {результат:.{series.DIGITS}f}")
    return 0


def обработать_integrate(args):
    """Обработчик команды integrate."""
    F, формула, low, high, closed = integration.FUNCTIONS[args.func]
    a = args.start
    b = args.to
    шагов = args.steps

    # проверка параметров — до начала расчёта и до вывода формулы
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
    """Обработчик команды fill."""
    arrays.check_fill(args.count, args.low, args.high)
    values = arrays.generate_array(args.count, args.low, args.high, args.seed)
    вывести_массив(values, args.output)
    return 0


def обработать_sort(args):
    """Обработчик команды sort."""
    values = прочитать_массив(args.input)
    descending = args.order == "desc"
    метод = sorting.METHODS[args.method]

    измерить(f"sort ({args.method})", метод, [values, descending])

    вывести_массив(values, args.output)
    print("Массив отсортирован.")
    return 0


def обработать_search(args):
    """Обработчик команды search."""
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"искомое число вне диапазона ±{arrays.MAX_SEARCH}")

    values = прочитать_массив(args.input)
    arrays.check_sorted(values)

    index = arrays.binary_search(values, args.value)

    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1

    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def обработать_select(args):
    """Обработчик команды select."""
    values = прочитать_массив(args.input)
    значение = selection.statistic(values, args.rank, args.seed)
    print(f"Значение порядковой статистики: {значение}")
    return 0


def обработать_shuffle(args):
    """Обработчик команды shuffle."""
    values = прочитать_массив(args.input)
    arrays.shuffle(values, args.seed)
    вывести_массив(values, args.output)
    print("Массив перемешан.")
    return 0


# таблица обработчиков команд
HANDLERS = {
    "solve": обработать_solve,
    "stats": обработать_stats,
    "series": обработать_series,
    "integrate": обработать_integrate,
    "fill": обработать_fill,
    "sort": обработать_sort,
    "search": обработать_search,
    "select": обработать_select,
    "shuffle": обработать_shuffle,
}


def main(argv=None):
    """Точка входа."""
    parser = построить_разборщик()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print("ОШИБКА:", error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
