import re, sys
from itertools import groupby

for line in sys.stdin:
    line = line.rstrip('\n')
    verb, text = line.split(' ', 1)
    if verb == 'pack':
        result = ''.join(f'{len(list(run))}{c}' for c, run in groupby(text))
    elif re.fullmatch('([1-9][0-9]*[^0-9])+', text):
        result = ''.join(c * int(n) for n, c in re.findall('([0-9]+)([^0-9])', text))
    else:
        result = 'not packed'
    print(f'{line} -> {result}')
