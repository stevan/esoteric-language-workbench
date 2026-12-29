#!/usr/bin/env python3
"""Judge a build of the redo by programs its builders weren't given.

    python3 lab/rs-slight/judge.py BUILD      a checkout, built, with its oracle

Each probe uses only what the plan has in scope, and must print what the
first rs-slight prints. Then `ring` and `fib` are timed against it, the
best of five, with the most memory each took (this needs `cc`).
"""

import os
import subprocess
import sys
import tempfile
import time

PROBES = {
    # step 1
    'float-edge': '(print (+ 1073741823 1)) (print (* 65536 65536)) (print (- (- 0 1073741824) 1)) (print (+ 0.1 0.2))',
    'shadowed': "(define x 1) (defun f () x) (define x 2) (print (f)) (let g (lambda (x) (do (let x (+ x 1)) x))) (print (g 5) x)",
    'deep-print': '(defun nest (n acc) (if (== n 0) acc (nest (- n 1) (list acc)))) (define a (nest 200000 ())) (define b (nest 200000 ())) (print (eq? a a)) (print (str/len (str/concat a)))',
    'deep-recursion': '(defun count (n) (if (== n 0) 0 (+ 1 (count (- n 1))))) (print (count 500000))',
    'deep-code': '(print ' + '(+ 1 ' * 300 + '0' + ')' * 300 + ')',
    'rest-args': '(defun f (a ...more) (list a more)) (pprint (f 1)) (pprint (f 1 2 3)) (pprint (map (lambda (x) (* x x)) (range 1 5 1)))',
    # step 2
    'handler-order': "(pprint (handle (lambda () (handle (lambda () (perform 'a)) (lambda (e k) (list 'in (resume k (perform 'b)))))) (lambda (e k) (list 'out e (resume k 1)))))",
    'twice': "(pprint (try (lambda () (handle (lambda () (perform 'a)) (lambda (e k) (do (resume k 1) (resume k 2))))) (lambda (e) (cadr e))))",
    'match-shapes': "(defun f (x) (match x (() 'none) ((:a n) n) ((a b ...rest) (list b rest)) (_ 'other))) (pprint (map f (list () '(:a 5) '(1 2 3 4) 7 '(9))))",
    'arity': '(pprint (try (lambda () ((lambda (a b) a) 1)) (lambda (e) (cadr e))))',
    # step 3
    'failed-join': "(pprint (proc/run (lambda () (let p (fork (car 5))) (try (lambda () (proc/join p)) (lambda (e) e)))))",
    'mailbox-order': "(proc/run (lambda () (let me (proc/self)) (fork (do (proc/send me 1) (proc/send me 2) (proc/send me 3))) (print (proc/recv) (proc/recv) (proc/recv))))",
    'many': '(print (proc/run (lambda () (list/sum (map (lambda (p) (proc/join p)) (map (lambda (i) (fork (* i i))) (range 1 2000 1)))))))',
    # step 4
    'past-ascii': '(print (str/len "héllo ☺")) (print (str/sub "héllo ☺" 1 3)) (print (str/index-of "héllo ☺" "☺")) (pprint (str/split "a,,b," ","))',
    'dictionary': "(define d (dict/with () :a 1 :b 2)) (print (dict/get d :a 0) (dict/get d :z 9) (dict/has? d :b) (length (dict/keys (dict/put d :a 3))) (dict/get d :a 0))",
    # step 5
    'two-arguments': '(defrecord p/any () ()) (defrecord p/x (p/any) ()) (defrecord p/y (p/any) ()) (defgeneric f (a b)) (defmethod f ((a p/any) (b p/any)) "any") (defmethod f ((a p/x) (b p/y)) (concat "xy then " (next-method a b))) (print (f (p/x) (p/y)) ", " (f (p/y) (p/x)))',
    'no-method': '(defrecord p/x () ()) (defgeneric f (a)) (defmethod f ((a p/x)) 1) (pprint (try (lambda () (f 5)) (lambda (e) (car e))))',
}
HERE = os.path.dirname(os.path.abspath(__file__))


def says(slight, path):
    r = subprocess.run([slight, os.path.basename(path)], cwd=os.path.dirname(path), stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
    return r.stdout.decode(errors='replace') + (f'exit: {r.returncode}\n' if r.returncode else '')


# A child's ru_maxrss on Linux includes what its parent held when it was
# started, so measured from Python nothing reads under Python's own 13 MB.
# This parent holds about a megabyte.
MEASURE = r'''
#include <stdio.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <unistd.h>
int main(int argc, char **argv) {
    struct rusage u;
    int status;
    pid_t pid = fork();
    if (pid == 0) {
        if (!freopen("/dev/null", "w", stdout)) _exit(127);
        execv(argv[1], argv + 1);
        _exit(127);
    }
    if (pid < 0 || wait4(pid, &status, 0, &u) < 0 || status) return 1;
    printf("%ld\n", (long)u.ru_maxrss);
    return 0;
}
'''


def measurer(tmp):
    src, exe = os.path.join(tmp, 'measure.c'), os.path.join(tmp, 'measure')
    with open(src, 'w', encoding='utf-8') as f:
        f.write(MEASURE)
    subprocess.run(['cc', '-O2', '-o', exe, src], check=True)
    return exe


def best(measure, slight, path):
    """(seconds, KB): the best time and the most memory of five runs."""
    seconds, kb = [], []
    for _ in range(5):
        t = time.time()
        r = subprocess.run([measure, slight, path], capture_output=True, text=True, check=True)
        seconds.append(time.time() - t)
        kb.append(int(r.stdout) // (1024 if sys.platform == 'darwin' else 1))
    return min(seconds), max(kb)


def main(build):
    old = os.path.join(build, 'build', 'oracle', 'slight')
    new = os.environ.get('SLIGHT', os.path.join(build, 'target', 'release', 'slight'))
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in PROBES.items():
            path = os.path.join(tmp, name + '.slight')
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text + '\n')
            a, b = says(old, path), says(new, path)
            print(('ok   ' if a == b else 'FAIL ') + name)
            if a != b:
                bad += 1
                print(f'  first: {a[:300]!r}\n  this:  {b[:300]!r}')
        fib = os.path.join(tmp, 'fib.slight')
        with open(fib, 'w', encoding='utf-8') as f:
            f.write('(defun fib (n) (if (< n 2) n (+ (fib (- n 1)) (fib (- n 2)))))\n(print (fib 25))\n')
        measure = measurer(tmp)
        for name, path in (('fib', fib), ('ring', os.path.join(HERE, 'base', 'wanted', 'ring.slight'))):
            (t1, m1), (t2, m2) = best(measure, old, path), best(measure, new, path)
            print(f'{name}: {t2:.3f} s and {m2} KB; the first one, {t1:.3f} s and {m1} KB')
    print(f'{len(PROBES)} probes, {bad} failed')
    return 1 if bad else 0


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(os.path.abspath(sys.argv[1])))
