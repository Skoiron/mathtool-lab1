"""Разбор параметров командной строки."""

import argparse
from calc import arrays, series, integration, sorting


def построить_разборщик():
    """Создаёт разборщик и возвращает его."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — расчёты над уравнениями, рядами и массивами",
        allow_abbrev=False,
    )

    subparsers = parser.add_subparsers(dest="command")

    # команда solve
    solve_parser = subparsers.add_parser(
        "solve",
        help="решение уравнения A*x^2 + B*x + C = 0",
        allow_abbrev=False,
    )
    solve_parser.add_argument("-a", type=int, help="коэффициент A")
    solve_parser.add_argument("-b", type=int, help="коэффициент B")
    solve_parser.add_argument("-c", type=int, help="коэффициент C")

    # команда stats
    stats_parser = subparsers.add_parser(
        "stats",
        help="показатели последовательности чисел",
        allow_abbrev=False,
    )
    stats_parser.add_argument("--input", help="имя файла, из которого читаются числа")

    # команда series
    series_parser = subparsers.add_parser(
        "series",
        help="сумма знакочередующегося ряда",
        allow_abbrev=False,
    )
    series_parser.add_argument(
        "--func",
        required=True,
        choices=sorted(series.FORMULAS.keys()),
        help="какой ряд суммировать",
    )
    group = series_parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int, help="сколько слагаемых сложить")
    group.add_argument("--eps", type=float, help="до какой величины слагаемого считать")

    # команда integrate
    integrate_parser = subparsers.add_parser(
        "integrate",
        help="численное интегрирование методом левых прямоугольников",
        allow_abbrev=False,
    )
    integrate_parser.add_argument(
        "--func",
        required=True,
        choices=sorted(integration.FUNCTIONS.keys()),
        help="какую функцию интегрировать",
    )
    integrate_parser.add_argument(
        "--from",
        dest="start",
        type=float,
        required=True,
        help="нижний предел интегрирования",
    )
    integrate_parser.add_argument(
        "--to",
        type=float,
        required=True,
        help="верхний предел интегрирования",
    )
    integrate_parser.add_argument(
        "--steps",
        type=int,
        required=True,
        help="на сколько прямоугольников делится отрезок",
    )

    # команда fill
    fill_parser = subparsers.add_parser(
        "fill",
        help="создание массива случайных чисел",
        allow_abbrev=False,
    )
    fill_parser.add_argument(
        "-c", "--count",
        type=int,
        required=True,
        help="количество элементов, от 1 до 1000000",
    )
    fill_parser.add_argument(
        "--min",
        dest="low",
        type=int,
        default=arrays.MIN_VALUE,
        help=f"нижняя граница значений, по умолчанию {arrays.MIN_VALUE}",
    )
    fill_parser.add_argument(
        "--max",
        dest="high",
        type=int,
        default=arrays.MAX_VALUE,
        help=f"верхняя граница значений, по умолчанию {arrays.MAX_VALUE}",
    )
    fill_parser.add_argument("--seed", type=int, help="начальное значение генератора")
    fill_parser.add_argument(
        "-o", "--output",
        help="файл для созданного массива; без него вывод на экран",
    )

    # команда sort
    sort_parser = subparsers.add_parser(
        "sort",
        help="сортировка массива",
        allow_abbrev=False,
    )
    sort_parser.add_argument(
        "-m", "--method",
        required=True,
        choices=sorted(sorting.METHODS.keys()),
        help="метод сортировки",
    )
    sort_parser.add_argument(
        "--order",
        choices=["asc", "desc"],
        default="asc",
        help="направление сортировки: asc — по возрастанию, desc — по убыванию",
    )
    sort_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом; без него ввод с клавиатуры",
    )
    sort_parser.add_argument(
        "-o", "--output",
        help="файл для отсортированного массива; без него вывод на экран",
    )

    # команда search
    search_parser = subparsers.add_parser(
        "search",
        help="двоичный поиск числа в массиве по возрастанию",
        allow_abbrev=False,
    )
    search_parser.add_argument(
        "-v", "--value",
        type=int,
        required=True,
        help="искомое целое число, модуль не больше 1000",
    )
    search_parser.add_argument(
        "-i", "--input",
        help="файл с массивом по возрастанию; без него ввод с клавиатуры",
    )

    # команда select
    select_parser = subparsers.add_parser(
        "select",
        help="поиск k-й порядковой статистики без полной сортировки",
        allow_abbrev=False,
    )
    select_parser.add_argument(
        "-k", "--rank",
        type=int,
        required=True,
        help="номер статистики, от 1 до длины массива",
    )
    select_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом; без него ввод с клавиатуры",
    )
    select_parser.add_argument("--seed", type=int, help="начальное значение генератора")

    # команда shuffle
    shuffle_parser = subparsers.add_parser(
        "shuffle",
        help="перемешивание массива",
        allow_abbrev=False,
    )
    shuffle_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом; без него ввод с клавиатуры",
    )
    shuffle_parser.add_argument("--seed", type=int, help="начальное значение генератора")
    shuffle_parser.add_argument(
        "-o", "--output",
        help="файл для перемешанного массива; без него вывод на экран",
    )

    return parser
