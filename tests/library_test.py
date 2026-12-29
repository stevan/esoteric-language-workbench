#!/usr/bin/env python3
"""The library, tried: what's in it is right, a check of it that fails
when it should, a program taken into a project and run there, and pages
sent back. Projects are made as sync_test.py makes them."""

import glob
import os
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sync_test
from sync_test import ROOT, PARTS, commit, ok, run, write

TOOL = os.path.join('workbench', 'tools', 'library.py')
SYNC = os.path.join('workbench', 'tools', 'sync.py')


def main(tmp):
    code, said = run('python3', TOOL, 'check', cwd=ROOT)
    ok('the library is laid out as it says, and its answers are right', code == 0, said)

    bench = os.path.join(tmp, 'bench')
    os.makedirs(bench)
    run('git', 'init', '-q', '-b', 'main', cwd=bench)
    for part in PARTS:
        shutil.copytree(os.path.join(ROOT, part), os.path.join(bench, part), ignore=shutil.ignore_patterns('__pycache__'))
    commit(bench)

    # The check, made to fail.
    library = os.path.join(bench, 'workbench', 'library')
    task = os.path.join(library, 'programs', 'rpn', 'task.md')
    trap = os.path.join(library, 'traps', 'host-names.md')
    for name, path, a, b, expected in (
            ('a wrong output', os.path.join(library, 'programs', 'rpn', 'output'), '= 7', '= 8', 'does not print output'),
            ('a kind that is not one', task, 'kind: ordinary', 'kind: usual', 'its kind is not one of'),
            ('a line left out', trap, '- met in:', 'met in:', 'no `- met in:` line'),
            ('a line it does not know', task, '- ran:', '- ran: x\n- speed:', '`- speed:` is not one of its lines')):
        was = open(path).read()
        assert a in was, (path, a)
        write(path, was.replace(a, b, 1), 'w')
        code, said = run('python3', TOOL, 'check', cwd=bench)
        ok(f'the library\'s check fails on {name}', code != 0 and expected in said, said)
        write(path, was, 'w')
    os.makedirs(os.path.join(library, 'programs', 'half'))
    code, said = run('python3', TOOL, 'check', cwd=bench)
    ok('and on a program with no task', code != 0 and 'half: no task.md' in said, said)
    os.rmdir(os.path.join(library, 'programs', 'half'))

    code, said = run('python3', TOOL, 'maps', 'sorting', cwd=bench)
    ok('a search finds what has every word', code == 0 and 'word-count' in said and 'sieve' not in said, said)
    code, said = run('python3', TOOL, 'nothinghasthis', cwd=bench)
    ok('and says when nothing has', code != 0 and 'nothing' in said, said)

    # A project whose language, .tiny, happens to be Python, so that the library's own
    # answers can stand for programs written in it.
    new = os.path.join(tmp, 'new')
    run('python3', SYNC, 'start', new, cwd=bench)
    for file in ('t/run.sh', 't/checks.py'):
        path = os.path.join(new, file)
        text = open(path).read()
        assert '.lang' in text
        text = text.replace('EXT=.lang', 'EXT=.tiny').replace("ext='.lang'", "ext='.tiny'")
        text = text.replace('    node bin/langc.ts -o "$2" "$1"', '''    printf '#!/bin/sh\\nexec python3 -I "%s/%s" "$@"\\n' "$PWD" "$1" >"$2" && chmod +x "$2"''')
        write(path, text, 'w')
    names = ('word-count', 'find-text', 'log-append')
    for name in names:
        code, said = run('python3', TOOL, 'take', name, cwd=new)
        ok(f'take brings {name}', code == 0 and os.path.exists(os.path.join(new, 'wanted', name + '.expected')), said)
    code, said = run('python3', TOOL, 'take', 'word-count', cwd=new)
    ok('and will not bring it twice', code != 0 and 'there already' in said, said)
    code, said = run('make', 'checks', cwd=new)
    ok('tasks with nothing written are counted as wanted', code == 0 and 'wanted: 3 programs don\'t run yet: find-text, log-append, word-count' in said, said)
    os.makedirs(os.path.join(new, 'examples'))
    for name in names:
        shutil.copyfile(os.path.join(library, 'programs', name, 'python.py'), os.path.join(new, 'wanted', name + '.tiny'))
        for path in glob.glob(os.path.join(new, 'wanted', name + '.*')):
            os.rename(path, os.path.join(new, 'examples', os.path.basename(path)))
    for time in ('', ', and again, with the file it wrote gone'):
        code, said = run('make', 'test', cwd=new)
        ok('they pass as examples, with their input and arguments' + time, code == 0 and '3 tests, 0 failed' in said and 'wanted: 0' in said, said)
    ok('and leave no file behind', not glob.glob(os.path.join(new, '**', 'visits.log'), recursive=True))

    # Sending things back.
    offer = os.path.join(new, 'to-workbench')
    page = os.path.join(offer, 'library', 'traps', 'a-new-one.md')
    method = os.path.join(offer, 'method', 'PROCESS.md')
    for path in (page, method):
        os.makedirs(os.path.dirname(path))
    write(page, '# A new one\n\n- where: here\n- met in: new\n\nIt goes wrong.\n')
    shutil.copyfile(os.path.join(new, 'workbench', 'method', 'PROCESS.md'), method)
    write(method, 'A lesson.\n')
    code, said = run('make', 'checks', cwd=new)
    ok('a project says what it has to send back', code == 0 and 'to-workbench/: 2 files to send back' in said, said)
    code, said = run('python3', SYNC, 'collect', new, cwd=new)
    ok('only the workbench collects', code != 0 and 'from a clone of the workbench' in said, said)
    code, said = run('python3', SYNC, 'collect', new, 'library/traps', cwd=bench)
    here = os.path.join(library, 'traps', 'a-new-one.md')
    process = os.path.join(bench, 'workbench', 'method', 'PROCESS.md')
    ok('collect brings only the part asked for', code == 0 and os.path.exists(here) and 'A lesson.' not in open(process).read(), said)
    run('git', 'init', '-q', '-b', 'main', cwd=new)
    for k, v in (('user.name', 't'), ('user.email', 't@example.com')):
        run('git', 'config', k, v, cwd=new)
    commit(new)
    code, said = run('python3', SYNC, 'collect', 'file://' + new, cwd=bench)
    ok('and the rest, from a repository\'s address', code == 0 and 'changed method/PROCESS.md' in said.replace('  ', ' ') and open(process).read().endswith('A lesson.\n'), said)
    code, said = run('python3', TOOL, 'check', cwd=bench)
    ok('what came passes the library\'s check', code == 0 and 'pages' in said, said)
    commit(bench)
    code, said = run('python3', SYNC, 'update', '--from', bench, cwd=new)
    code, said = run('make', 'checks', cwd=new)
    ok('after an update the project hears that they can go', code == 0 and 'can go: library/traps/a-new-one.md, method/PROCESS.md' in said, said)
    write(os.path.join(tmp, 'secret'), 'mine\n')
    os.symlink(os.path.join(tmp, 'secret'), os.path.join(offer, 'library', 'traps', 'link.md'))
    code, said = run('python3', SYNC, 'collect', new, cwd=bench)
    ok('a link is refused', code != 0 and 'is a link' in said and not os.path.exists(os.path.join(library, 'traps', 'link.md')), said)


if __name__ == '__main__':
    for name in [n for n in os.environ if n.startswith('GIT_')]:
        del os.environ[name]
    with tempfile.TemporaryDirectory() as tmp:
        main(os.path.realpath(tmp))
    print(f'library: {sync_test.failed} failed')
    sys.exit(1 if sync_test.failed else 0)
