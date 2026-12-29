# The calculator

A calculator for working the process out on: a program is one expression,
in Lisp's brackets, compiled to C by TypeScript that Node runs as it is,
and its value is printed. It's the workbench's worked example and the
subject of the experiments in `lab/`; it isn't going to become anything
else.

`workbench/` here is a link to the workbench's own, two directories up, so
the calculator always runs the shared checks as they are now.

## Status

**Steps 0 to 2 of [`docs/PLAN.md`](docs/PLAN.md) are done**: a reader
with positions, a program of one expression compiled to C and linked
with `runtime/rt.c` (D2), integers of 63 bits (D4), the five operators
on two arguments each (D3), division C's way (D5), faults ending the
program (D6; golden tests 000, 001, and 010 to 015 from
`t/models/arith.py`), compile errors as unit tests (D7), and the
mechanical checks, `t/checks.py` (D8, D10). Step 2 (D11 to D14):
`#true` and `#false` as immediates tagged `11` (golden tests 021, 023,
024), the six comparisons on integers, `==` and `!=` on any values
(020, from `t/models/compare.py`), and `if`, the test checked to be a
boolean, only the taken branch run (022); built by Haiku 5.5 on a step
marked medium. Step 3 (D15 to D17): `bit/and`, `bit/or` and `bit/xor`,
and the shifts `bit/shl` (checked as a multiplication, so `overflow`)
and `bit/shr` (floor division), a count outside 0 to 62 faulting `bad
shift`; golden tests 030 to 036 from `t/models/bits.py`, which Haiku 5.5
wrote, the model being the step's large part, and committed red before
the code (the model's fold is a balanced tree, for clang's bracket
limit). Not agreed, and avoided by the tests: which fault reports when a
call could fault two ways (a boolean value and a bad count, say; the
runtime checks the boolean first). Step 4 (D18, D19): `(** a b)` on two
integers, a negative exponent
faulting `bad exponent` and `a ** 0` being 1 (D19, a default the builder
had to add, since D18 gave only the operator); golden tests 040 to 045
from `t/models/pow.py`, written and committed red before the code, by
Sonnet 5.5. Step 5 (D20 to D27): `(within n expr)`, a budget of
operator applications (all seventeen operators, one each; literals, `if`
and `within` free), the charge after an operator's operands and before
its checks, nesting with every budget in force, `n` any expression
evaluated outside its own budget, `budget spent` and `bad budget` as
faults (D21 to D24, accepted by the person from three proposals);
evaluation left to right (D25), which gcc and clang had disagreed on;
golden tests 050 to 069, written by hand from the step and committed red
before the code. The runtime keeps `spent` and `limit` (D27), each
operator function charging first; the generated C puts two list operands
in temporaries and a `within` in a comma expression (D26). Proposed by
Opus and built by Sonnet 5.5 on a step marked medium. **Next:** nothing agreed. Not agreed: which
fault reports when one operator could fault two ways, and the bracket
limit.

## Read first, in this order

1. [`docs/LANGUAGE.md`](docs/LANGUAGE.md): the language as it is, every
   form and builtin, for someone writing programs in it.
2. [`docs/DESIGN.md`](docs/DESIGN.md): the design as agreed, on a page.
3. [`docs/PLAN.md`](docs/PLAN.md): the build order.
4. [`docs/DECISIONS.md`](docs/DECISIONS.md): why, and what was turned
   down. Check it before "improving" something; it may have been decided
   against.
5. [`workbench/method/PROCESS.md`](workbench/method/PROCESS.md): how the
   work is done, and why.

## Working rules

- **Aggressively simple** is the main design rule. When a feature needs
  machinery, say so and offer to cut or change it.
- **Propose before building** any change to language semantics, a new
  special form or builtin, or anything
  marked (open). Give options and a recommendation. Record the outcome in
  `docs/DECISIONS.md` (who decided, why, what was rejected) and update
  `docs/DESIGN.md`.
- When a special form or builtin is added or changes, update
  `docs/LANGUAGE.md` (no tables there).
- Keep a working compiler with passing tests at the end of every step
  (Ghuloum). Each step adds golden tests.
- **Examples bend to the language, not the other way round.** When an
  example needs something the compiler or runtime doesn't do, change the
  example, or leave it out; don't add to the language to make it pass.
- Verify a reported misbehavior against an independent implementation
  before calling it a bug.
- When a change moves an expected output that a model in `t/models/`
  wrote, rerun the model; don't patch the file. A patched file leaves the
  model stale, and the next change finds the two disagreeing.
- When editing with scripts, assert that each replacement matched.
- Test timing uses a virtual clock; real time is never used in tests.
- Update the Status section above as steps land.
- A commit that touches the implementation names its decision or plan
  step in the subject (`make hooks` installs the check).
- The builder of a step doesn't read `t/referee/`: it's the second
  implementation the step's model is checked against, and agreement
  means nothing if one was copied from the other.
- At the start of a step, compare the step's **Size** line with your own
  model, by `workbench/method/MODELS.md`, and say so if they don't match. Then: in
  a session with a person, stop and ask; as a sub-agent with no one to
  ask, build and put the mismatch first in your report, unless the
  brief says to stop. Escalate on `MODELS.md`'s signals as they come.

## Code style

- Four spaces an indent.
- The compiler is functions over the reader's forms, one file per pass.
- What the host platforms impose, as it was learned: C doesn't order
  a call's arguments: never pass a variable and a call that sets it in
  the same argument list (`runtime/rt.c`'s arithmetic read `r` before
  `__builtin_add_overflow` set it under clang, and gcc hid it), and
  never two arguments that can fault or charge a budget: the compiler
  puts an operator's two list operands in temporaries with the comma
  operator (D26). The
  cloud machine's `cc` is gcc; the Mac's is clang; run the suite with
  `LANG_CC=clang` too before calling a runtime change done, and `make
  sanitize`, which found the second one: a left shift of a negative
  value is undefined before C23, so the tag multiplies instead. Clang
  also stops at 256 levels of brackets, so a generated expression that
  nests one level per term of a long chain won't compile (the bit model
  folds as a tree for this); the compiler itself nests one level per
  operator, so a program that deep fails under clang too, and nothing
  fixes that yet.
- Comments explain why, not what.

## Toolchain

- Node 22.18 or later (it runs the compiler's TypeScript as it is, so
  the compiler uses only erasable syntax: no parameter properties, no
  enums) and a C compiler as `cc`.
- `t/run.sh t/000-int.lang` checks the setup; it should end
  `1 tests, 0 failed`.

## Layout

| Path | |
|---|---|
| `bin/` | The driver |
| `compiler/src/` | One file per pass: `reader.ts`, `codegen.ts`; and `sexp.ts`, `errors.ts` |
| `compiler/tests/` | Unit tests, per pass |
| `runtime/` | The runtime, in C: `rt.h`, `rt.c` |
| `t/` | Golden tests: `NNN-name.ext` + `NNN-name.expected`; `run.sh`; `models/`; `referee/` (an evaluator of the language from the decisions, run over every test by `checks.py`; the builder of a step doesn't read it) |
| `workbench/` | Shared: the method, the common checks, the decision browser |
| `build/` | Output (ignored) |

## Commands

- `make test`: the unit tests, the golden tests, then the mechanical
  checks (`t/checks.py`). A few seconds.
- `make unit`, `make golden`, `make checks`: one at a time.
  `t/run.sh t/000-int.lang` runs one golden test; `JOBS=1` runs them
  one at a time. `make models` reruns every model and writes its
  files; `make commits` checks the subjects since origin/main; `make
  hooks` installs the commit-msg hook.
- `make check`: `tsc --noEmit` (`npm install` once, for it).
- `make sanitize`: the golden tests under UBSan and ASan, not part of
  `make test` (it needs clang's sanitizer runtime).
- `node bin/langc.ts -o out file.lang`: compile and link. It writes
  `out.c` next to `out`. Exit codes: 0 ok, 1 compile error, 2 usage or
  toolchain error, or a file it can't read or write; a fault in the
  compiler itself is `langc: internal error: ...` with Node's stack.
  `LANG_CC` overrides the C compiler.
- `make decisions`: `build/decisions.html`, a browser of the decision log.
  `make index` writes `docs/INDEX.md`, which documents this short don't
  need.

The runtime prints the program's value, then a newline, and exits 0. A
fault is `fault: ...` on stderr and exit 1. The golden tests check
stdout and stderr together, plus `exit: N` when the status isn't 0.
