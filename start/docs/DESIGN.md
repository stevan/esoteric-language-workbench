# [fill: name] design

This is the design as agreed so far. [`DECISIONS.md`](DECISIONS.md) has
the reasons and the alternatives that were turned down, and
[`PLAN.md`](PLAN.md) has the build order. Anything marked **(open)** is a
default the agent proposed that hasn't been confirmed: it's fine to build
on, but bring it up before baking it in further.

## Goals

- **[fill: What the language is.]** One line each, with the `Dn` that
  settled it.
- **[fill: Who it's for, and at what scale.]** The answers that fit a big
  system aren't automatically right for a small one.
- **Aggressively simple.** Anything that adds complexity gets cut or
  changed. Practical beats pure.
- **[fill: How it's compiled, and to what.]**
- **[fill: What's borrowed and what's new.]**

## Non-goals

- [fill: What it's not for. Each one saves a proposal later.]

## The language

[fill: The forms, the values, the evaluation model. Short; `LANGUAGE.md` has
them in full for a user.]

## The core rule

[fill: The one decision everything else leans on, if there is one. In
a64-slight it was where a process may wait, which decided what a waiting
process holds, and so the collector, the scheduler and the calling
convention. Name it, so a proposal that touches it is recognised.]

## What the host gives, and what the language overrides

[fill: For an interpreter, or anything that runs on another language's runtime;
cut it otherwise. `workbench/method/PROCESS.md`, "An interpreter instead of a
compiler", has the reasons. For each line: what the host does, which decision
governs, and what the interpreter does: **inherits** (and the test that
shows that's right), **overrides** (and how), or **asks** (a question for
the person, under Open questions). Answer it at step 0, before the code;
a step that brings a new kind of value adds its lines.]

- **Integers**, their range, and what happens past it: [fill: ]
- **Division, remainder and exponentiation**: [fill: ]
- **Bit operations and shifts**: [fill: ]
- **Comparison and equality, across types**: [fill: ]
- **Printing a value**: [fill: ]
- **Strings**: what a character is, indexing, ordering, escapes, invalid
  source text, a byte order mark: [fill: ]
- **Names**: whether a program's name can find something of the host's
  (`toString`, `constructor`): [fill: ]
- **The order of evaluation, and of a collection's contents**: [fill: ]
- **Errors before running, faults, and the exit**: what an uncaught
  exception does, how output is flushed, how the status is set: [fill: ]
- **Depth and tail calls**: how deep the host's stack goes, and what a
  program nested deeper does: [fill: ]
- **Time**: [fill: ]

## Values and memory

[fill: Encodings, allocation, collection.]

## The runtime

[fill: What it does and doesn't do; what's written in the language instead.]

## The compiler

[fill: Passes, the shape of the code, targets.]

## Open questions

[fill: Each **(open)** item, in one place, so the person can settle them in a
batch.]
