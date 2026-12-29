#!/usr/bin/env python3
"""The shared folder, tried: projects made in a temporary directory from
a commit of this repository, updated, edited and broken. The commit is
made in a clone, with the working tree's files, so nothing here needs to
be committed first and nothing here is touched."""

import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = ['workbench', 'start']
failed = 0


def run(*args, cwd):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def ok(name, true, said=''):
    global failed
    print(('ok   ' if true else 'FAIL ') + name)
    if not true:
        failed += 1
        print(said)


def write(path, text, mode='a'):
    with open(path, mode, encoding='utf-8') as f:
        f.write(text)


def commit(repo):
    run('git', 'add', '-A', cwd=repo)
    code, said = run('git', '-c', 'user.name=t', '-c', 'user.email=t@example.com', '-c', 'commit.gpgsign=false',
                     'commit', '-q', '--no-verify', '-m', 'as it is', cwd=repo)
    assert code == 0, said


def main(tmp):
    bench = os.path.join(tmp, 'bench')
    os.makedirs(bench)
    run('git', 'init', '-q', '-b', 'main', cwd=bench)
    for part in PARTS:
        shutil.copytree(os.path.join(ROOT, part), os.path.join(bench, part), ignore=shutil.ignore_patterns('__pycache__'))
    commit(bench)
    sync = os.path.join('workbench', 'tools', 'sync.py')

    # A new language.
    new = os.path.join(tmp, 'new')
    code, said = run('python3', sync, 'start', new, cwd=bench)
    ok('start makes a project', code == 0 and os.path.exists(os.path.join(new, 'CLAUDE.md')), said)
    code, said = run('make', 'test', cwd=new)
    ok('a new project passes its tests, and counts its blanks', code == 0 and '0 tests' in said and 'blanks: left to fill in: CLAUDE.md' in said, said)
    write(os.path.join(new, 'wanted', 'log.lang'), 'a program\n')
    code, said = run('make', 'checks', cwd=new)
    ok('a wanted program is counted, and fails nothing', code == 0 and "wanted: 1 programs don't run yet: log" in said, said)
    write(os.path.join(new, 't', '000-x.lang'), '42\n')
    code, said = run('make', 'checks', cwd=new)
    ok('a test with no .expected fails', code != 0 and 'no .expected' in said, said)
    write(os.path.join(new, 't', '000-x.expected'), '42\n')
    runner = os.path.join(new, 't', 'run.sh')
    text = open(runner).read()
    assert 'node bin/langc.ts -o "$2" "$1"' in text
    write(runner, text.replace('node bin/langc.ts -o "$2" "$1"', '''printf '#!/bin/sh\\ncat "%s/%s"\\n' "$PWD" "$1" >"$2" && chmod +x "$2"'''), 'w')
    code, said = run('make', 'test', cwd=new)
    ok('the runner runs a test through `build`', code == 0 and '1 tests, 0 failed' in said, said)
    own = os.path.join(new, 't', 'checks.py')
    text = open(own).read()
    assert 'own={}' in text
    write(own, text.replace('own={}', "own={'mine': lambda: ['mine: went wrong']}"), 'w')
    code, said = run('make', 'checks', cwd=new)
    ok('a check of the project\'s own runs with the rest', code != 0 and 'FAIL mine: went wrong' in said, said)
    write(own, text, 'w')

    # The checks on documents, each made to fail.
    def checks():
        code, said = run('make', 'checks', cwd=new)
        return code != 0, said
    guide = os.path.join(new, 'docs', 'LANGUAGE.md')
    page = open(guide).read()
    write(guide, page + '\n```lang\nhello\n```\n\n```output\nhello\n```\n', 'w')
    bad, said = checks()
    ok('a program in the documents is run', not bad and 'docs: 1 programs run' in said, said)
    write(guide, page + '\n```lang\nhello\n```\n\n```output\ngoodbye\n```\n', 'w')
    bad, said = checks()
    ok('and fails when it prints something else', bad and '-goodbye' in said, said)
    write(guide, page + '\n```lang\nhello\n```\n\nSome words.\n\n```output\nhello\n```\n', 'w')
    bad, said = checks()
    ok('and fails with no output straight after it', bad and 'no output block after it' in said, said)
    write(guide, page, 'w')
    plan, orders = os.path.join(new, 'docs', 'PLAN.md'), os.path.join(new, 'CLAUDE.md')
    planned, ordered = open(plan).read(), open(orders).read()
    row = '| 0 | The smallest program, end to end | next |\n'
    assert row in planned and '**Next:** [fill:' in ordered
    for name, rows, expected in (
            ('a state that is not one', '| 0 | x | done |\n', "is 'done', not one of"),
            ('a step twice', row + row, 'has two rows'),
            ('two next steps', row + '| 1 | y | next |\n', 'are all next')):
        write(plan, planned.replace(row, rows), 'w')
        bad, said = checks()
        ok(f'the step table fails on {name}', bad and expected in said, said)
    write(plan, planned.replace(row, '| 0 | `a|b` | built |\n| 1 | y | next |\n'), 'w')
    at = ordered.index('**Next:** [fill:')
    stale = ordered[:at] + '**Next:** step 0, a thing.' + ordered[ordered.index('\n\n', at):]
    write(orders, stale, 'w')
    bad, said = checks()
    ok('CLAUDE.md naming another next step fails', bad and 'names step 0, and docs/PLAN.md has step 1' in said, said)
    write(orders, stale.replace('step 0, a thing', 'step 1, a thing'), 'w')
    bad, said = checks()
    ok('and naming the right one passes', not bad and 'steps: 1 built, 1 next' in said, said)
    write(orders, ordered + 'x' * 20000, 'w')
    bad, said = checks()
    ok('a CLAUDE.md that has grown too long fails', bad and 'every session loads it' in said, said)
    write(orders, ordered, 'w')
    run('make', 'index', cwd=new)
    bad, said = checks()
    listed = open(os.path.join(new, 'docs', 'INDEX.md')).read()
    ok('make index lists decisions and steps', not bad and '- D1 (DECISIONS.md:' in listed and 'PLAN.md:' in listed, said + listed)
    write(plan, planned + '\n### 9. Another\n', 'w')
    bad, said = checks()
    ok('an index out of date fails', bad and '`make index`' in said, said)
    os.remove(os.path.join(new, 'docs', 'INDEX.md'))
    write(plan, planned, 'w')
    code, said = run('make', 'decisions', cwd=new)
    ok('the browser is built from a new project\'s log', code == 0 and os.path.exists(os.path.join(new, 'build', 'decisions.html')), said)

    # The runner stops what runs away.
    text = open(runner).read()
    write(os.path.join(new, 't', '001-spin.lang'), 'x\n')
    write(os.path.join(new, 't', '001-spin.expected'), 'x\n')
    for name, body, expected in (
            ('never ends', 'exec sleep 30', 'killed after 1s'),
            ('prints without end', 'exec yes', 'stopped: it printed more than')):
        write(runner, text.replace('''printf '#!/bin/sh\\ncat "%s/%s"\\n' "$PWD" "$1" >"$2"''', f'''printf '#!/bin/sh\\n{body}\\n' >"$2"'''), 'w')
        r = subprocess.run(['./t/run.sh', 't/001-spin.lang'], cwd=new, capture_output=True, text=True, env={**os.environ, 'TIMEOUT': '1' if 'ends' in name else '20'})
        ok(f'the runner stops a program that {name}', r.returncode != 0 and expected in r.stdout, r.stdout + r.stderr)
    write(runner, text, 'w')
    for name in ('001-spin.lang', '001-spin.expected'):
        os.remove(os.path.join(new, 't', name))

    # The commit check, through a real commit, and in a directory of a
    # larger repository too.
    for name, where in (('new', new), ('nested', os.path.join(tmp, 'big', 'lang'))):
        top = new
        if name == 'nested':
            top = os.path.join(tmp, 'big')
            shutil.copytree(new, where)
            shutil.rmtree(os.path.join(where, '.git'), ignore_errors=True)
        run('git', 'init', '-q', '-b', 'main', cwd=top)
        for k, v in (('user.name', 't'), ('user.email', 't@example.com'), ('commit.gpgsign', 'false')):
            run('git', 'config', k, v, cwd=top)
        run('make', 'hooks', cwd=where)
        os.makedirs(os.path.join(where, 'bin'), exist_ok=True)
        write(os.path.join(where, 'bin', 'x'), 'x\n')
        run('git', 'add', '-A', cwd=top)
        code, said = run('git', 'commit', '-m', 'something', cwd=top)
        ok(f'the hook refuses an implementation commit with no decision ({name})', code != 0 and 'names no decision' in said, said)
        code, said = run('git', 'commit', '-m', 'step 0: something', cwd=top)
        ok(f'and takes one that names its step ({name})', code == 0, said)

    # A project that exists.
    old = os.path.join(tmp, 'old')
    os.makedirs(old)
    write(os.path.join(old, 'CLAUDE.md'), 'mine\n')
    code, said = run('python3', sync, 'start', old, cwd=bench)
    ok('start leaves a file that is there alone', code == 0 and open(os.path.join(old, 'CLAUDE.md')).read() == 'mine\n', said)
    bare = os.path.join(tmp, 'bare')
    code, said = run('python3', sync, 'install', bare, cwd=bench)
    ok('install gives the shared folder and nothing else', code == 0 and os.listdir(bare) == ['workbench'], said)
    code, said = run('python3', sync, 'install', bare, cwd=bench)
    ok('and refuses to do it twice', code != 0 and 'already' in said, said)

    # Edits.
    page = os.path.join(bare, 'workbench', 'method', 'PROCESS.md')
    extra = os.path.join(bare, 'workbench', 'tools', 'extra.py')
    was = open(page).read()
    code, said = run('python3', sync, 'check', cwd=bare)
    ok('check passes as installed', code == 0, said)
    write(page, 'an edit\n')
    code, said = run('python3', sync, 'check', cwd=bare)
    ok('check finds an edit', code != 0 and 'PROCESS.md: edited here' in said, said)
    code, said = run('python3', sync, 'update', '--from', bench, cwd=bare)
    ok('update refuses, and keeps the edit', code != 0 and 'PROCESS.md: edited here' in said and open(page).read().endswith('an edit\n'), said)
    write(page, was, 'w')
    write(extra, '')
    code, said = run('python3', sync, 'check', cwd=bare)
    ok('check finds an added file', code != 0 and 'extra.py: added here' in said, said)
    os.remove(extra)
    os.remove(page)
    code, said = run('python3', sync, 'check', cwd=bare)
    ok('check finds a removed file', code != 0 and 'PROCESS.md: removed here' in said, said)
    write(page, was)

    # An improvement in the workbench reaches the project.
    write(os.path.join(bench, 'workbench', 'method', 'PROCESS.md'), 'better\n')
    code, said = run('python3', sync, 'install', os.path.join(tmp, 'x'), cwd=bench)
    ok('install refuses changes that are not committed', code != 0 and 'not committed' in said, said)
    os.remove(os.path.join(bench, 'workbench', 'tools', 'decisions', 'page.html'))
    write(os.path.join(bench, 'workbench', 'tools', 'new.py'), '# new\n')
    commit(bench)
    code, said = run('python3', sync, 'update', '--from', bench, cwd=bare)
    there = lambda *p: os.path.exists(os.path.join(bare, 'workbench', *p))
    ok('update brings a change, an addition and a removal', code == 0 and '3 files changed' in said
       and open(page).read().endswith('better\n') and there('tools', 'new.py') and not there('tools', 'decisions', 'page.html'), said)
    ok('and leaves nothing beside the folder', os.listdir(bare) == ['workbench'])
    code, said = run('python3', sync, 'check', cwd=bare)
    ok('check passes after an update', code == 0, said)
    code, said = run('python3', sync, 'update', cwd=bare)
    ok('update remembers where it came from', code == 0 and '0 files changed' in said, said)

    # Failures leave what was there.
    code, said = run('python3', sync, 'update', '--ref', 'nowhere', cwd=bare)
    ok('an update that fails changes nothing', code != 0 and run('python3', sync, 'check', cwd=bare)[0] == 0, said)
    os.remove(os.path.join(bare, 'workbench', 'MANIFEST'))
    code, said = run('python3', sync, 'check', cwd=bare)
    ok('a missing manifest fails, and does not pass for the workbench', code != 0 and 'MANIFEST is missing' in said, said)
    code, said = run('python3', sync, 'update', '--from', bench, '--force', cwd=bare)
    ok('and --force puts it back', code == 0 and run('python3', sync, 'check', cwd=bare)[0] == 0, said)
    code, said = run('python3', sync, 'update', cwd=bench)
    ok('the workbench will not update itself', code != 0 and 'own folder' in said, said)


if __name__ == '__main__':
    # A hook's git variables would point every git here at the wrong repository.
    for name in [n for n in os.environ if n.startswith('GIT_')]:
        del os.environ[name]
    with tempfile.TemporaryDirectory() as tmp:
        main(os.path.realpath(tmp))
    print(f'sync: {failed} failed')
    sys.exit(1 if failed else 0)
