# The workbench's decisions

What was decided about the workbench itself, in the form it asks of a
language's log. **User** means Stevan decided it; **default** means the
agent proposed it and it wasn't discussed, so it's fair to revisit. The
numbers are `W1` and on, so that a `D12` is always a language's.

**W1. SMOL is a repository of its own.** *(User, 29 December 2026: "Yes
let's move SMOL to its own repo.")* It was finished, and sat on an
experiment's branch where nobody would find it.

**W2. The files every language uses are shared, not copied and
forgotten.** *(User, 29 December 2026: "Yes, share the checks", after "The
copying the repo approach didn't not work as evidenced by curly not
migrating back, and further usage would lead to divergence.")* curly
improved the decision browser and added a great deal to the checks, and
none of it reached here. Rejected: keeping each language separate and
carrying good ideas over by hand, which is what had been happening.

**W3. Sharing is a folder, `workbench/`, that a project never edits, with
a command that updates it and a check that fails when it was edited.**
*(The agent's recommendation, with W2.)* Plain files work in a cloud
session, on a Mac, in `make` and in a git hook alike. `MANIFEST` records
the version and each file's checksum. Rejected: a Claude Code plugin,
since its files aren't offered to `make` or a git hook, and a cloud session
doesn't pick up one that a repository declares; a git submodule, which is
easy to get wrong and is an extra clone in every session.

**W4. The repository is split by who owns a file**: `workbench/` is
shared, `start/` becomes the project's, `example/` is the calculator,
`lab/` is the experiments. *(Default, from `SKETCH.md`.)* Before, one
`CLAUDE.md` was both the template and the calculator's: curly's first act
was to take the calculator out, and SMOL finished with the template's
blanks still in it.

**W5. A project's own checks are in its own `t/checks.py`, which calls the
shared ones.** *(Default)* curly added 52 functions to its copy of the one
file, which is why the copy couldn't be updated.

**W6. The runner, `t/run.sh`, isn't shared.** *(Default)* Every language
has changed how a program is built and run. It starts from `start/`, with
that part in one function at the top.
