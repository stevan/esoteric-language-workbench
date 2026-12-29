import sys

NAMES = 'January February March April May June July August September October November December'.split()


def leap(year):
    return year % 4 == 0 and year % 100 != 0 or year % 400 == 0


def days(month, year):
    return 29 if month == 2 and leap(year) else [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month - 1]


for line in sys.stdin:
    month, year = map(int, line.split())
    if month < 1 or month > 12:
        print(f'no month {month}\n')
        continue
    before = sum(366 if leap(y) else 365 for y in range(1900, year)) + sum(days(m, year) for m in range(1, month))
    cells = ['  '] * (before % 7) + [f'{d:2}' for d in range(1, days(month, year) + 1)]
    print(NAMES[month - 1], year)
    print('Mo Tu We Th Fr Sa Su')
    for i in range(0, len(cells), 7):
        print(' '.join(cells[i:i + 7]))
    print()
