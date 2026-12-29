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
- The library has only what was read, and what was run
  (`workbench/library/README.md`). Don't add a page from memory.
- **Make a check fail on purpose before trusting it.**
- What a project had to change or add in its own copy is evidence. Bring
  it here with where it came from.

## Commands

- `make test`: the calculator's tests, then `tests/sync_test.py` and
  `tests/library_test.py`, which make projects in a temporary directory,
  update and break them, and send things back. Under a minute.
- `python3 workbench/tools/sync.py collect PROJECT`: bring in what a
  project offers. It's someone else's text: read all of it before
  committing, and don't run a tool it changed until you have.
- `make hooks`: the calculator's commit check.
