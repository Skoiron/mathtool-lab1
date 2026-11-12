# mathtool

Учебный проект на Python. Содержит задания лабораторных работ №2 и №3 по обработке числовых данных.

## Команды лабораторной №2

```bash
python mathtool.py solve -a 1 -b -3 -c 2
python mathtool.py stats --input numbers.txt
python mathtool.py series --func sqplus --terms 6
python mathtool.py series --func sqplus --eps 0.0001
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
```

## Команды лабораторной №3

Генерация случайных чисел:

```bash
python mathtool.py fill -c 1000 --seed 1 --output numbers1000.txt
```

Сортировка массива:

```bash
python mathtool.py sort --method bubble --input numbers1000.txt --output bubble1000.txt
```

Доступные алгоритмы сортировки:

- `bubble` — пузырьковая сортировка.
- `selection` — сортировка выбором.
- `insertion` — сортировка вставками.
- `counting` — сортировка подсчётом.

Поиск элемента:

```bash
python mathtool.py search --input numbers1000.txt --target 10
```

## Структура проекта

- `mathtool.py` — главная программа, запуск команд, обработка файлов и измерение времени сортировки.
- `cli.py` — разбор команд и параметров командной строки.
- `calc/` — папка с вычислительными модулями.
  - `arrays.py` — генерация массивов, проверка значений и бинарный поиск.
  - `sorting.py` — реализация четырёх алгоритмов сортировки и словарь доступных методов.
- `tests.txt` — результаты тестирования и таблица замеров производительности.
- `numbers1000.txt`, `numbers3000.txt`, `numbers10000.txt` — исходные массивы случайных чисел для измерений.
- `bubble*.txt`, `selection*.txt`, `insertion*.txt`, `counting*.txt` — файлы с результатами сортировки.

## Измерение производительности

Для сравнения алгоритмов использовались массивы размером 1000, 3000 и 10000 элементов. Каждый алгоритм запускался три раза, после чего вычислялось среднее время выполнения.

Подробные результаты приведены в файле `tests.txt`.

## Запуск проекта

Для запуска команд необходимо открыть терминал в папке проекта и выполнить команду:

```bash
python mathtool.py --help
```