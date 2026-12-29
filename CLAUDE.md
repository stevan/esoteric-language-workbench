# Working on the workbench

This repository is the method and tools for building languages with an
agent. It isn't a language itself. `README.md` has the picture.

## Where things go

| Directory | Whose it is | When you change it |
|---|---|---|
| `workbench/` | Every project's | It reaches projects that didn't ask. Keep it general: nothing about one language, no link out of the folder but by full URL, and only Python's standard library |
| `start/` | A new project's, from then on | It reaches new projects only. A blank is `[fill: ...]` |
| `example/calculator/` | The calculator's | It has its own `CLAUDE.md` and decision log; follow them |
| `lab/` | A record | Add to it; don't rewrite what a run found |
| `docs/` | This repository's | `DECISIONS.md` for what was decided, `SKETCH.md` for what's next |

`example/calculator/workbench` is a link to `workbench/`, so the
calculator's tests are the shared checks' tests too.

## Working rules

- **Aggressively simple.** Each rule and tool here is one every project
  carries. Something is added when a project has needed it.
- **Propose before changing** the method, or what a project receives. Give
  options and a recommendation, and record the outcome in
  `docs/DECISIONS.md`, numbered `W1` and on, so that a `D12` is always a
  language's.
- A rule comes with what went wrong without it.
- **Make a check fail on purpose before trusting it.**
- What a project had to change or add in its own copy is evidence. Bring
  it here with where it came from.

## Commands

- `make test`: the calculator's tests, then `tests/sync_test.py`, which
  makes projects in a temporary directory, and updates and breaks them.
  A few seconds.
- `make hooks`: the calculator's commit check.
