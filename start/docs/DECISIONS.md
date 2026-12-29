# Decision log

What was decided, why, and what was turned down. **User** means
[fill: the person] decided it; **default** means the agent proposed it and
it wasn't explicitly discussed. Defaults are fair to revisit. Open
questions are listed at the end of [`DESIGN.md`](DESIGN.md).

An entry has: a number that's never reused, a one-line title in bold, the
attribution in italics (quote the person where the words matter), the
reason, and `Rejected:` with each alternative and why it lost. A decision
that's later changed stays, with a note pointing to the entry that changed
it; the new entry says what it retires. Sections group entries by subject;
number by time.

The first decisions are the scope, and they're the person's: what the
language is for, what it isn't, where its right answers come from.

## Scope

## Language

## Implementation

## Project

**D1. Golden tests' expected output comes from an independent source,
never from the implementation.** *(Default)* See
`workbench/method/golden-tests.md`. `t/checks.py` enforces the half it
can: a file a model writes is what the model writes now.

**D2. The programs in `wanted/` say whether the language is useful, and
only the person changes one.** *(Default)* A step says which it gets
running, and a refusal says what it costs an ordinary program. A port
bends to the language instead, and the bend is noted; the third time the
same one is made, its cause is worth a proposal. Rejected: every example
bending, with nothing counted, which leaves nobody to speak for the
programmer.

**D3. A commit that touches the implementation names a decision or a plan
step in its subject.** *(Default)* So a change is found from the log and
the log from a change.
