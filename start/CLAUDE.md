# [fill: name]

[fill: what the language is, what it runs on, what it's written in. Two
or three sentences.]

## What it's for

[fill: who will write what in it. The kinds of program, not the ideas.]

The programs in `wanted/` are what that means in practice. They measure
whether the language is useful, as the tests measure whether it's right,
and both matter.

## Status

**What a person can do with it now:** [fill: in plain words, without
decision numbers.]

**Next:** [fill: "step 1, ...", as `docs/PLAN.md`'s table has it, and
which wanted programs it gets running.]

Keep this to a few lines: it's loaded into every session. The account of
each step, with its counts, goes in `docs/STATUS-LOG.md`, which isn't.
`make checks` fails when this file passes 20,000 bytes.

## Where to look

Search first, and read the part that answers the question. Once the
documents are long, `make index` writes `docs/INDEX.md`, a line for each
decision and step with where it is; search that.

| Question | Read |
|---|---|
| What does the language do, for someone writing programs in it? | `docs/LANGUAGE.md` |
| What was agreed about the design? | `docs/DESIGN.md`; **(open)** marks what hasn't been confirmed |
| Why is it so, and what was turned down? | `docs/DECISIONS.md`; check it before "improving" something |
| What's built, what's to come, and what's parked? | `docs/PLAN.md` |
| What came before? | `docs/BACKGROUND.md`; `workbench/library/prior-art/` for what other projects read |
| Has another project met this bug? | `workbench/library/traps/`; read them all before step 0, they're short |
| How do we work, and why? | `workbench/method/PROCESS.md` |

## What to build

- **Useful before clever.** The next step is the one that gets the most
  wanted programs running. A step that gets none running says so in its
  first line, and why it should come first anyway.
- **Aggressively simple.** When a feature needs machinery, say so and
  offer to cut or change it. Cut machinery, not usefulness.
- **A refusal has a cost, like a feature.** A proposal that refuses,
  faults on or leaves out something shows an ordinary program it affects
  and what its author would have to write instead. Stopping a wanted
  program, or one in `examples/`, needs the person's word.
- **Ports bend to the language; wanted programs don't.** When a ported
  program needs something the language doesn't do, change the port and
  note the bend in `docs/PLAN.md`. The third time the same bend is made,
  propose removing its cause.
- **Measure first** when a feature's reason is a measurement, such as
  speed. Build it only if a prototype shows the gain.

## Who decides

- **Propose before building** any change to the language's semantics, a
  new form or builtin, a change to [fill: the core rule], or anything
  marked (open). Record the outcome in `docs/DECISIONS.md` (who decided,
  why, what was rejected) and update `docs/DESIGN.md`.
- **Ask the person at most three questions at a time**: the ones that
  change what programs mean. Show each as a short program and what it
  would do under each choice, with a recommendation. List the rest as
  defaults they can overrule. A person sent thirty decisions is approving
  them, not making them.
- **Small things stay small.** A fix that changes what no wanted program
  or example does, and overturns no decision, needs a test and a clear
  commit. It doesn't need a proposal, a review or a decision.
- **Get out of the weeds.** After two rounds on a case that no wanted
  program or example meets, stop. Put it under "Parked" in
  `docs/PLAN.md`, in one line with the program that shows it, say so, and
  go back to the step.
- **Step back once the core runs**, by the third step at the latest, then
  every five steps, or whenever the person asks, by
  `workbench/method/PROCESS.md`, "Stepping back".

## What's right

- **Expected output never comes from the implementation**
  (`workbench/method/golden-tests.md`). In this language it comes from
  [fill: the oracle: an existing implementation, a referee, models, by
  hand].
- [fill: if the oracle is an existing implementation, what's promised to
  match it and what isn't. Where its answer is an accident of how it was
  built, this language chooses its own.]
- When a change moves an output a model wrote, rerun the model; don't
  patch the file.
- Verify a reported misbehavior against an independent implementation
  before calling it a bug.
- Test timing uses a virtual clock; real time is never used in tests.

## Working rules

- Keep a working language with passing tests at the end of every step.
  Each step adds golden tests.
- When a form or builtin is added or changes, update `docs/LANGUAGE.md`
  in the same commit. Its programs are run by `make checks`.
- When editing with scripts, assert that each replacement matched.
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
  check only this language needs goes in `t/checks.py`. Something every
  project would want, a lesson, a trap or something you read included, goes
  in `to-workbench/`, laid out as `workbench/` is (its README).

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
| `wanted/` | Programs the language should run and doesn't yet |
| `examples/` | Programs it does run; each with a `.expected` is a golden test |
| `docs/` | The documents above |
| `t/` | Golden tests, `NNN-name` with its `.expected`; `run.sh`, the runner; `checks.py`, this language's checks; `models/`; `referee/`, if there is one |
| `workbench/` | Shared: the method, the common checks, the decision browser |
| `build/` | Output (ignored) |

[fill: the implementation's own directories.]

## Commands

`make test` runs everything. The `Makefile`'s first lines have the rest.
