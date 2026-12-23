# mathtool-lab1

Учебный проект по программированию на Python. Консольное приложение
`mathtool` с расчётами, работой с массивами и сортировками.

## Лабораторные работы

- Лабораторная работа №1 — решение уравнения A·x² + B·x + C = 0.
- Лабораторная работа №2 — показатели последовательности, суммы рядов,
  численное интегрирование.
- Лабораторная работа №3 — генерация массивов, сортировки, двоичный поиск.
- Лабораторная работа №4 — оптимальные алгоритмы сортировки: quick, merge,
  heap (всего в команде `sort` семь методов).

## Запуск

Все команды выполняются из корня проекта (`python mathtool.py ...`):

```powershell
python mathtool.py --help

# Лабораторная работа №1
python mathtool.py solve -a 1 -b -3 -c 2

# Лабораторная работа №2
python mathtool.py stats --input numbers.txt
python mathtool.py series --func sqplus --terms 6
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000

# Лабораторная работа №3
python mathtool.py fill -c 20 --min -10 --max 10 --seed 1 -o example.txt
python mathtool.py sort -m counting -i example.txt
python mathtool.py search -v 5 -i example_sorted.txt

# Лабораторная работа №4
python mathtool.py sort -m quick -i example.txt
python mathtool.py sort -m merge --order desc -i example.txt
python mathtool.py sort -m heap -i example.txt -o result.txt
```

Методы сортировки в команде `sort`: `bubble`, `selection`, `insertion`,
`counting`, `quick`, `merge`, `heap`. Параметр `--order` задаёт
направление: `asc` (по возрастанию, по умолчанию) или `desc`.

## Тестирование

```powershell
python -m unittest discover -s tests -v
python проверка.py
```

Результаты тестирования и замеры времени — в `tests.txt`.
