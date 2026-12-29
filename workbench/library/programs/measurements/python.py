import math, re, sys

numbers, skipped = [], 0
for line in sys.stdin:
    if re.fullmatch(r'-?[0-9]+(\.[0-9]+)?', line.strip()):
        numbers.append(float(line))
    else:
        skipped += 1
numbers.sort()
n = len(numbers)
mean = sum(numbers) / n
print(f'{n} measurements, {skipped} lines skipped')
for name, value in (('smallest', numbers[0]), ('largest', numbers[-1]), ('mean', mean),
                    ('median', (numbers[(n - 1) // 2] + numbers[n // 2]) / 2),
                    ('deviation', math.sqrt(sum((x - mean) ** 2 for x in numbers) / n))):
    print(f'{name:10}{value:8.2f}')
