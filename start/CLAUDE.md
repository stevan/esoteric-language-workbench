# [fill: name]

[fill: what the language is, what it runs on, what it's written in. Two
or three sentences.]

## Status

[fill: what's built, by plan step, in a few lines.]

**Next:** [fill: the step to propose or build.]

Keep this short: it's loaded into every session. The account of each step,
with its counts, goes in `docs/STATUS-LOG.md`, which isn't.

## Where to look

Search first, and read the part that answers the question.

| Question | Read |
|---|---|
| What does the language do, for someone writing programs in it? | `docs/LANGUAGE.md` |
| What was agreed about the design? | `docs/DESIGN.md`; **(open)** marks what hasn't been confirmed |
| Why is it so, and what was turned down? | `docs/DECISIONS.md`; check it before "improving" something |
| What's built, and what's to come? | `docs/PLAN.md` |
| What came before, and what's parked? | `docs/BACKGROUND.md` |
| How do we work, and why? | `workbench/method/PROCESS.md` |

## Working rules

- **Aggressively simple** is the main design rule. When a feature needs
  machinery, say so and offer to cut or change it.
- **Propose before building** any change to the language's semantics, a
  new form or builtin, a change to [fill: the core rule], or anything
  marked (open). Give options and a recommendation. Record the outcome in
  `docs/DECISIONS.md` (who decided, why, what was rejected) and update
  `docs/DESIGN.md`.
- **Expected output never comes from the implementation**
  (`workbench/method/golden-tests.md`). In this language it comes from
  [fill: the oracle: an existing implementation, a referee, models, by
  hand].
- When a change moves an output a model wrote, rerun the model; don't
  patch the file.
- Keep a working language with passing tests at the end of every step.
  Each step adds golden tests.
- **Examples bend to the language, not the other way round.** When an
  example needs something the language doesn't do, change the example, or
  leave it out.
- Verify a reported misbehavior against an independent implementation
  before calling it a bug.
- When a form or builtin is added or changes, update `docs/LANGUAGE.md`
  in the same commit.
- When editing with scripts, assert that each replacement matched.
- Test timing uses a virtual clock; real time is never used in tests.
- A commit that touches the implementation names its decision or plan
  step in the subject (`make hooks` installs the check).
- The builder of a step doesn't read `t/referee/`, if there is one: it's
  the second implementation, and agreement means nothing if one was
  copied from the other.
- At the start of a step, compare its **Size** line with your own model,
  by `workbench/method/MODELS.md`. If they don't match, say so: stop and
  ask in a session with a person; as a sub-agent, build and put it first
  in your report.
- **`workbench/` is shared with other projects: don't edit it here.** A
  check only this language needs goes in `t/checks.py`. A change every
  language would want is made in the workbench, then `make
  workbench-update` brings it here.

## Code style

- [fill: indentation, line width, naming.]
- [fill: the implementation's shape.]
- [fill: what the host platforms impose, as it's learned: the symptom and
  the fix.]
- Comments explain why, not what.

## Toolchain

- Python 3, for the checks and the models.
- [fill: what else it needs, and how to check that it's there.]

## Layout

| Path | |
|---|---|
| `docs/` | The documents above |
| `t/` | Golden tests, `NNN-name` with its `.expected`; `run.sh`, the runner; `checks.py`, this language's checks; `models/`; `referee/`, if there is one |
| `examples/` | Example programs; each with a `.expected` is a golden test |
| `workbench/` | Shared: the method, the common checks, the decision browser |
| `build/` | Output (ignored) |

[fill: the implementation's own directories.]

## Commands

`make test` runs everything. The `Makefile`'s first lines have the rest.
