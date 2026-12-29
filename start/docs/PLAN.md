# Plan

The language works and its tests pass at the end of every step, and each
step adds one feature. Steps are sized to be a session or two each.

Read [`DESIGN.md`](DESIGN.md) first. Where a step meets an **(open)**
item, propose options before building.

## Where the steps stand

A state is one of **built**, **begun**, **proposed**, **next** or
**outlined**, and one step at most is **next**. This table is the one
place that says so; `make checks` holds `CLAUDE.md`'s **Next:** to it, and
`make decisions` draws it.

| Step | What | State |
|---|---|---|
| 0 | The smallest program, end to end | next |

## Steps

Each step says which wanted programs it gets running, what it adds, what
it decides, what tests it adds and where their expected output comes from,
which documents it moves, and what it leaves out on purpose. **Traps**
names the pages of `workbench/library/traps/` it could hit, for its builder
to read, or says none: a builder reads what its step names. **Referee**
says whether a second implementation is wanted, and why; **Size** says how
capable a model it needs (`workbench/method/MODELS.md`).

### 0. The smallest program, end to end

Traps: [fill: traps]. Referee: none. Size: [fill: size].

[fill: one literal, read, run and printed; the runner; a golden test by
hand. If the language runs on another language's runtime, answer
DESIGN.md's "What the host gives" first.]

## Bends

What a ported program couldn't say, and what was written instead. The
third time the same bend is made, propose removing its cause.

## Parked

Cases that no wanted program or example meets: a line each, with the
program that shows it. They aren't forgotten, and they aren't next.
