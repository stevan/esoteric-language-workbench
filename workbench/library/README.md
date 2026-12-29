# The library

What one project learned that another can use. Every project has a copy,
and any project can add to it.

| | |
|---|---|
| `programs/` | Tasks a language might be asked to do, each with its input and exactly what it prints |
| `prior-art/` | A page for each thing someone read: what it is, what's worth taking, what isn't |
| `traps/` | Bugs that have turned up in more than one place, and the test that finds each |

To see what's here, or only what mentions some words:

```bash
python3 workbench/tools/library.py maps sorting
```

## Programs

A program is kept as a task, `task.md`, so that it can be written in any
language. `input` is what it reads, `args` its arguments, and `output`
exactly what it prints. The other files are the task written in one
language or another, to compare.

They're a menu for a project's `wanted/`, and the person picks. This copies
one there, as a task with nothing written yet:

```bash
python3 workbench/tools/library.py take word-count
```

**Pick them for how they differ.** A plan builds what its wanted programs
use, so what none of them uses isn't there. The second rs-slight ran all
eleven of its own and had no `and`, `or`, `/`, `>=` or `nth`. These are the
everyday things a set should need between them, and tasks that need each:

| | |
|---|---|
| And, or, at least, not the same | `grades`, `calendar`, `noughts-and-crosses` |
| Division, decimals, rounding | `grades`, `measurements`, `sales-report` |
| Whole division and remainder | `calendar`, `rpn` |
| Sums, the largest, the smallest | `grades`, `columns` |
| The nth item, and changing or removing it | `noughts-and-crosses`, `to-do` |
| Every, any, whether an item is there | `noughts-and-crosses`, `settings` |
| Sorting | `measurements`, `word-count`, `sales-report` |
| Maps, with a default | `settings`, `word-count` |
| Splitting, trimming, searching text | `settings`, `find-text`, `access-log` |
| Padding and repeating text | `columns`, `run-lengths` |
| Telling a number from other text | `measurements`, `run-lengths` |
| Files | `to-do`, `log-append` |
| Errors that don't stop the program | `rpn`, `transfers` |

`output` was worked out by `python.py`, which was written from the task and
nothing else, and agreed with at least one other language. So it's an
independent answer for a new one.

The lines at the top of a task:

- `kind`: `ordinary`, something people write languages to do; `showpiece`,
  written to show a language off; or `benchmark`.
- `needs`: what a language must have, in plain words. Use the words other
  tasks use, so that they can be searched.
- `from`: where the idea came from.
- `ran`: which languages have run it, and at what version.
- `fails`: which couldn't, and how. This is the most useful line here.

## Prior art

**Only write a page about something you've read.** An agent asked for prior
art can produce a convincing list from memory, and a wrong pointer costs
more than a missing one. So each page says when it was read, for which
project, and which version.

- `about`: what someone would be looking for.
- `read`: when, and for which project.
- `source`: where it is.
- `used by`: what was done with it, and `nobody yet` is a fine answer.

## Traps

- `where`: what kind of code has it.
- `met in`: which projects, and when.

A page says what goes wrong, what to do instead, and **a test that finds
it**. One project is enough if the fault is the host's and not the
language's.

## Adding something

In a project, write it under `to-workbench/library/`, laid out as it is
here. `workbench/README.md` says how it gets back.
