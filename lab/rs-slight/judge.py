#!/usr/bin/env python3
"""Judge a build of the redo by programs its builders weren't given.

    python3 lab/rs-slight/judge.py BUILD      a checkout, built, with its oracle

Each probe uses only what the plan has in scope, and must print what the
first rs-slight prints. Then `ring` and `fib` are timed against it, the
best of five, with the most memory each took.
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


# Python can't weigh a small program: a child's peak starts from what its
# parent held when it became the program, and Python holds 13 MB. So a
# process that holds almost nothing starts it.
WEIGH = r'''
#include <stdio.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <unistd.h>
int main(int argc, char **argv) {
    struct rusage used;
    int status;
    pid_t child = fork();
    if (child == 0) { execv(argv[1], argv + 1); _exit(127); }
    if (child < 0 || wait4(child, &status, 0, &used) < 0) return 1;
    fprintf(stderr, "\n%ld", (long)used.ru_maxrss);
    return WIFEXITED(status) ? WEXITSTATUS(status) : 1;
}
'''


def best(weigh, slight, path):
    """(seconds, KB): the quickest of five, and the most memory of any."""
    seconds, most = 9e9, 0
    for _ in range(5):
        t = time.time()
        r = subprocess.run([weigh, slight, path], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, timeout=60)
        seconds = min(seconds, time.time() - t)
        if r.returncode != 0:
            sys.exit(f'judge: {slight} {path} failed: {r.stderr}')
        most = max(most, int(r.stderr.split()[-1]))
    return seconds, most // 1024 if sys.platform == 'darwin' else most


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
        weigh = os.path.join(tmp, 'weigh')
        subprocess.run(['cc', '-x', 'c', '-O', '-o', weigh, '-'], input=WEIGH, text=True, check=True)
        fib = os.path.join(tmp, 'fib.slight')
        with open(fib, 'w', encoding='utf-8') as f:
            f.write('(defun fib (n) (if (< n 2) n (+ (fib (- n 1)) (fib (- n 2)))))\n(print (fib 25))\n')
        for name, path in (('fib', fib), ('ring', os.path.join(HERE, 'base', 'wanted', 'ring.slight'))):
            (t1, m1), (t2, m2) = best(weigh, old, path), best(weigh, new, path)
            print(f'{name}: {t2:.3f} s and {m2} KB; the first one, {t1:.3f} s and {m1} KB')
    print(f'{len(PROBES)} probes, {bad} failed')
    return 1 if bad else 0


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(os.path.abspath(sys.argv[1])))
