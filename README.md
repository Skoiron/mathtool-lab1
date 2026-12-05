# mathtool

Консольное приложение на Python. Учебный проект по дисциплине
«Разработка консольных приложений»: лабораторные работы № 1—5.

Проект развивается в одном репозитории: каждая следующая работа добавляет
команды, не меняя поведения предыдущих.

## Требования

- Python 3.12 или новее (проверено на 3.14.7);
- Git — для работы с репозиторием;
- сторонние библиотеки не используются, только стандартная библиотека.

## Команды

### Работа № 1 — решение уравнения A·x² + B·x + C = 0

```bash
python mathtool.py solve                      # коэффициенты вводятся с клавиатуры
python mathtool.py solve -a 1 -b -3 -c 2      # коэффициенты заданы параметрами
```

### Работа № 2 — показатели, ряды, интегрирование

```bash
python mathtool.py stats --input numbers.txt
python mathtool.py series --func sqplus --terms 6
python mathtool.py series --func sqplus --eps 0.0001
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
```

### Работа № 3 — массивы: генерация, сортировки, поиск

```bash
python mathtool.py fill -c 20 --min -10 --max 10 --seed 1 -o small.txt
python mathtool.py sort -m counting -i small.txt -o sorted.txt
python mathtool.py search -v 5 -i sorted.txt
```

### Работа № 4 — оптимальные сортировки

Добавлены методы `quick` (быстрая сортировка Хоара), `merge` (слиянием) и
`heap` (пирамидальная). Всего в команде `sort` доступно семь методов:

```bash
python mathtool.py sort -m quick -i example.txt
python mathtool.py sort -m merge --order desc -i example.txt
python mathtool.py sort -m heap -i example.txt -o sorted.txt
```

| Метод | Алгоритм | Сложность (среднее / худшее) |
|---|---|---|
| `bubble` | пузырьком | O(n²) / O(n²) |
| `selection` | выбором | O(n²) / O(n²) |
| `insertion` | вставками | O(n²) / O(n²) |
| `counting` | подсчётом | O(n + k) / O(n + k) |
| `quick` | быстрая Хоара | O(n log n) / O(n²) |
| `merge` | слиянием | O(n log n) / O(n log n) |
| `heap` | пирамидальная | O(n log n) / O(n log n) |

### Работа № 5 — порядковая статистика, перемешивание, модульные тесты

```bash
python mathtool.py select -k 4 -i selection.txt --seed 1
python mathtool.py shuffle -i selection.txt --seed 1 -o shuffled.txt
```

Модульные тесты:

```bash
python -m unittest discover -s tests -v
```

## Структура проекта

```
mathtool.py            точка входа: обработчики команд, ввод-вывод, замеры времени
cli.py                 разбор параметров командной строки (argparse)
calc/                  пакет с расчётной частью
    __init__.py        пустой файл, отмечает пакет
    equation.py        решение уравнения
    stats.py           показатели последовательности
    series.py          суммы рядов
    integration.py     численное интегрирование
    arrays.py          константы, генерация, проверки, двоичный поиск, перемешивание
    sorting.py         семь сортировок и таблица METHODS
    selection.py       разбиение Ломуто и поиск порядковой статистики
tests/                 модульные тесты unittest
    test_selection.py  statistic и partition
    test_arrays.py     shuffle
    test_sorting.py    все семь сортировок
    test_search.py     двоичный поиск и проверка упорядоченности
numbers.txt            пример данных для команды stats
example.txt            пример массива для сортировок
selection.txt          пример массива для select и shuffle
tests.txt              набор тестов команд и таблица замеров времени
README.md
.gitignore
```

## Принципы устройства

- Расчётные функции пакета `calc` не выполняют ввод-вывод: не вызывают
  `print`, `input` и `sys.exit`. Они получают данные параметрами и
  возвращают результат.
- Весь ввод-вывод сосредоточен в `mathtool.py`.
- Каждый показатель, ряд, подынтегральная функция и сортировка оформлены
  отдельной функцией; выбор между ними выполняется по таблице (`REPORT`,
  `FORMULAS`, `FUNCTIONS`, `METHODS`, `HANDLERS`), а не перечнем условий.
- Циклы суммирования и интегрирования не зависят от формулы: формула
  передаётся им параметром.
- Пределы из постановки задачи оформлены именованными константами в тех
  модулях, к которым относятся.
- Коды возврата: 0 — успех, 1 — ошибка данных, чтения или записи,
  2 — ошибка в параметрах командной строки (её выдаёт `argparse`).

## Запуск

Команды выполняются из корня проекта — файлы данных открываются
относительно текущего каталога:

```bash
python mathtool.py --help
```
