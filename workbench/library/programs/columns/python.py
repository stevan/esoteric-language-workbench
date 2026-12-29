import re, sys

rows = [line.rstrip('\n').split(',') for line in sys.stdin]
rows = [row + [''] * (len(rows[0]) - len(row)) for row in rows]
columns = list(zip(*rows))
widths = [max(len(cell) for cell in column) for column in columns]
right = [all(re.fullmatch(r'(-?[0-9]+)?', cell) for cell in column[1:]) for column in columns]
for i, row in enumerate(rows):
    print('  '.join(c.rjust(w) if r else c.ljust(w) for c, w, r in zip(row, widths, right)).rstrip())
    if i == 0:
        print('  '.join('-' * w for w in widths))
