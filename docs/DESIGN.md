# [name] design

This is the design as agreed so far. [`DECISIONS.md`](DECISIONS.md) has
the reasons and the alternatives that were turned down, and
[`PLAN.md`](PLAN.md) has the build order. Anything marked **(open)** is a
default the agent proposed that hasn't been confirmed: it's fine to build
on, but bring it up before baking it in further.

## Goals

- **[What the language is.]** One line each, with the `Dn` that
  settled it.
- **[Who it's for, and at what scale.]** The answers that fit a big
  system aren't automatically right for a small one.
- **Aggressively simple.** Anything that adds complexity gets cut or
  changed. Practical beats pure.
- **[How it's compiled, and to what.]**
- **[What's borrowed and what's new.]**

## Non-goals

- [What it's not for. Each one saves a proposal later.]

## The language

[The forms, the values, the evaluation model. Short; `LANGUAGE.md` has
them in full for a user.]

## The core rule

[The one decision everything else leans on, if there is one. In
a64-slight it was where a process may wait, which decided what a waiting
process holds, and so the collector, the scheduler and the calling
convention. Name it, so a proposal that touches it is recognised.]

## What the host gives, and what the language overrides

[For an interpreter, or anything that runs on another language's runtime;
cut it otherwise. `PROCESS.md`, "An interpreter instead of a compiler",
has the reasons. For each line: what the host does, which decision
governs, and what the interpreter does: **inherits** (and the test that
shows that's right), **overrides** (and how), or **asks** (a question for
the person, under Open questions). Answer it at step 0, before the code;
a step that brings a new kind of value adds its lines.]

- **Integers**, their range, and what happens past it: [ ]
- **Division, remainder and exponentiation**: [ ]
- **Bit operations and shifts**: [ ]
- **Comparison and equality, across types**: [ ]
- **Printing a value**: [ ]
- **Strings**: what a character is, indexing, ordering, escapes, invalid
  source text, a byte order mark: [ ]
- **Names**: whether a program's name can find something of the host's
  (`toString`, `constructor`): [ ]
- **The order of evaluation, and of a collection's contents**: [ ]
- **Errors before running, faults, and the exit**: what an uncaught
  exception does, how output is flushed, how the status is set: [ ]
- **Depth and tail calls**: how deep the host's stack goes, and what a
  program nested deeper does: [ ]
- **Time**: [ ]

## Values and memory

[Encodings, allocation, collection.]

## The runtime

[What it does and doesn't do; what's written in the language instead.]

## The compiler

[Passes, the shape of the code, targets.]

## Open questions

[Each **(open)** item, in one place, so the person can settle them in a
batch.]
