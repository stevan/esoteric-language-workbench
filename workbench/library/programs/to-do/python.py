import os, sys

FILE = 'to-do.txt'


def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return f.read().splitlines()


def save(items):
    with open(FILE, 'w') as f:
        f.writelines(item + '\n' for item in items)


for line in sys.stdin:
    line = line.rstrip('\n')
    verb, _, rest = line.partition(' ')
    items = load()
    if verb == 'add' and rest:
        save(items + [rest])
        print(f'added {len(items) + 1}: {rest}')
    elif verb in ('done', 'first') and rest:
        n = int(rest)
        if not 1 <= n <= len(items):
            print(f'there is no {n}')
            continue
        item = items.pop(n - 1)
        save([item] * (verb == 'first') + items)
        print(f'{verb}: {item}')
    elif line == 'list':
        for i, item in enumerate(items):
            print(f'{i + 1}. {item}')
        if not items:
            print('nothing to do')
    else:
        print(f'what is {line}?')
