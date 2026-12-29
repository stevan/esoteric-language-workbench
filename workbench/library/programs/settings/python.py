import re, sys

settings, section = {}, None
lines = [line.strip() for line in sys.stdin]
end = lines.index('---')
for n, line in enumerate(lines[:end], 1):
    name, equals, value = line.partition('=')
    if line == '' or line[0] == '#':
        pass
    elif line[0] == '[' and line[-1] == ']':
        section = line[1:-1]
    elif equals and name.strip() and section is not None:
        settings[f'{section}.{name.strip()}'] = value.strip()
    else:
        print(f'line {n}: not understood')
for line in lines[end + 1:]:
    name, _, default = line.partition(' or ')
    value = settings.get(name, default if _ else None)
    if value is None:
        print(f'{name} is not set')
    elif value in ('on', 'yes', 'true'):
        print(f'{name} is on')
    elif value in ('off', 'no', 'false'):
        print(f'{name} is off')
    elif re.fullmatch('[0-9]+', value):
        print(f'{name} is the number {value}')
    else:
        print(f'{name} is "{value}"')
