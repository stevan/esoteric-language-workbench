import sys

best = None
passed = everyone = 0
for line in sys.stdin:
    name, rest = line.rstrip('\n').split(':')
    scores = [int(s) for s in rest.split()]
    everyone += 1
    if not scores:
        print(f'{name:6}no scores')
        continue
    average = sum(scores) / len(scores)
    grade = 'A' if average >= 90 else 'B' if average >= 80 else 'C' if average >= 70 else 'D' if average >= 60 else 'F'
    ok = grade != 'F' and min(scores) >= 40
    passed += ok
    if best is None or average > best[0]:
        best = average, name
    print(f'{name:6}{average:6.1f}{min(scores):4}{max(scores):4} {grade} {"pass" if ok else "fail"}')
print(f'best: {best[1]}')
print(f'{passed} of {everyone} passed')
