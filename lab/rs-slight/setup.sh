#!/bin/sh
# setup.sh DIR: the redo's repository, ready for its first step: what the
# workbench gives a new project, what's in base/, and the pages of the
# first rs-slight's documents that the plan uses, cut at their headings.
set -e
cd "$(dirname "$0")/../.."
[ $# -eq 1 ] || { echo "usage: setup.sh DIR" >&2; exit 2; }
mkdir -p "$1"
to=$(cd "$1" && pwd)
[ ! -e "$to/CLAUDE.md" ] || { echo "$to has a CLAUDE.md already" >&2; exit 1; }
python3 workbench/tools/sync.py start "$to" >/dev/null
cp -R lab/rs-slight/base/. "$to"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q https://github.com/stevan/rs-slight "$tmp"
git -C "$tmp" checkout -q 54ecf43
python3 - "$tmp/docs" "$to/docs/reference" <<'PY'
import os, re, sys
docs, to = sys.argv[1:]
os.makedirs(to)
# Not wanted yet: the terminal, the browser, reloading code, stack traces.
OUT = {'Contents', 'Running programs', 'The terminal', 'Looking around', 'Code as data', 'Testing', 'When something goes wrong',
       'Layer 7: knowing where you are', 'Reading order'}
listed = ['# The first rs-slight\'s documents', '', 'Cut from its commit 54ecf43 at their headings. They say what was decided; `src/`', 'in them is code nobody here reads (D3).', '']
for doc, short in (('language', 'language'), ('interpreter-design', 'interpreter'), ('scheduler-design', 'scheduler'), ('records-design', 'records')):
    parts = re.split(r'^## ', open(f'{docs}/{doc}.md', encoding='utf-8').read(), flags=re.M)
    for part in parts[1:]:
        title = part.split('\n')[0]
        if title in OUT:
            continue
        name = f"{short}-{re.sub(r'[^a-z0-9]+', '-', title.lower().replace('`', '')).strip('-')}.md"
        open(f'{to}/{name}', 'w', encoding='utf-8').write('# ' + part.rstrip() + '\n')
        listed.append(f'- `{name}` ({len(part) // 1000 + 1} KB)')
open(f'{to}/README.md', 'w', encoding='utf-8').write('\n'.join(listed) + '\n')
PY
echo "$to is ready. Next: docs/briefs/lead.md"
