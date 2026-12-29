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

**W7. The method says who speaks for the programmer: `wanted/`.** *(The
agent's, on Stevan's asking that `start/CLAUDE.md` take a review of curly
into account, 29 December 2026; his to overturn.)* The review found curly
correct and too narrow: every rule pushed toward refusing, and none
defended being useful. Several of those rules were this repository's, and
`PROCESS.md` counted "nothing in the language is there because an example
wanted it" as a sign of success. Now the person writes five to ten
ordinary programs before step 0; they choose the next step, price a
refusal, and say what isn't worth chasing. "Examples bend to the language"
becomes a rule about ports. Rejected: dropping that rule, which does stop
a language growing by accident; a corpus gathered by the agent, whose idea
of an ordinary program is part of what's being checked.

**W8. Small things stay small, the person gets three questions at a time,
and every five steps an outsider steps back.** *(As W7.)* curly gave a
corner case the same proposal, review and decision as a feature, and put
34 decisions about types to Stevan in two days. The numbers, two rounds,
three questions and five steps, are guesses to be corrected by use.

**W9. What came back from curly and SMOL.** *(Default, on Stevan's "you can
bring back curly's tools now", 29 December 2026.)*
- From curly: the decision browser as it stands, the index of documents,
  the table of where each step stands with its check, and the runner's
  limit on output. Its size limit on `CLAUDE.md` is from curly's
  experience and not its code.
- From SMOL: running the programs in the language's documentation, and
  timing a test with an alarm instead of a job in the background.
- The step check is simpler than curly's, which read which steps were
  built out of a paragraph of prose. Here the table says it, and
  `CLAUDE.md` only names the next one.
- Left in curly until a second project needs them: the fuzzer, the scripts
  that break the implementation on purpose, the census, and its checks
  against perl.

curly is under the Artistic License and this is MIT. The browser came from
here, and what curly added to it is by the same author.

**W10. A library, shared like the tools: programs, prior art and traps.**
*(User, 29 December 2026: "a collection of different example programs, each
with metadata about what it would exercise in a language", and a background
file that "could become kind of a database of pointers to prior-art"; the
shape as proposed, on "Open PR, build library". Traps, and the details
below, are the agent's.)*
- **A program is a task with an exact output**, not a source file. curly,
  SMOL, a64-slight and rs-slight had some 150 example programs between them
  and no two did the same thing, so none could check another.
- **Its answer comes from Python written from the task**, and agreed with
  at least one other language when it was added.
- **It says which languages couldn't run it.** Of the first nine written as
  ordinary Perl, curly ran five.
- **A page of prior art says who read the thing and when.** Rejected:
  letting an agent fill it from what it knows, which is quick, plausible
  and sometimes invented.
- It's copied into every project while it's small. At about a megabyte it
  should be looked up instead.

**W11. A project offers and the workbench collects: `to-workbench/`, and
`sync.py collect`.** *(As W10: "It would be good if new projects could send
back updates and improvements in the same way as with other shared
resources"; the way is the agent's.)* A session in a language's repository
usually can't write to this one, but this one can read any public
repository. What's collected is reviewed as any change is, and nothing in
it is run on the way in. Rejected: a project opening the pull request
itself, which needs access it often doesn't have; and asking people to
remember, which is how curly's tools stayed in curly.

**W12. The first step back comes once the core runs, and its programs are
kept in `offered/`.** *(User, 29 December 2026: "yes to all three", to the
three questions the second rs-slight raised; the third step as the latest,
and the directory, are the agent's.)* That project ran all eleven of its
wanted programs and 3 of 16 others, and learned it in its last step. The 16
weren't saved. The person still chooses what goes into `wanted/` (W7).
Rejected: putting them there directly, which lets an agent say what's
ordinary.

**W13. A step in the plan names the traps it could hit.** *(User, as W12.)*
Step 1 of the second rs-slight was told to read `size-arithmetic`. Step 4
wasn't, and built the fault the page describes. Rejected: telling every
builder to read them all, which each would pay for.

**W14. Medium may build on the collector or the scheduler when there's an
oracle and a large model reads the diff, and small never does; costs are
compared by every request.** *(User, as W12.)* `MODELS.md` kept that work
for large models. Sonnet did it, with faults a reader could find; Haiku's
steps there left more. Medium may also lead a detailed plan. It's from one
run, and `MODELS.md` says so.

**W15. Eight more tasks in the library, chosen for the everyday operations
the first ten barely touch, and a table for picking by them.** *(User, 29
December 2026: "add some library tasks to the wanted/ library, so we have
more variety and avoid the weirdness of not including common builtins";
which tasks, and the table, are the agent's.)* Each ran in Python, Perl and
the first rs-slight with the same output. rs-slight-2 runs none of them as
written, so any would have shown what it lacked. Rejected: a list of
builtins every language must have, which says nothing about how they're
used, and isn't the same list for every language.

**W16. The workbench is for building something with an agent against an
independent source of truth, and keeping what each project teaches for the
next.** *(User, 29 December 2026: "That sentence matches"; the wording is the
agent's.)* Languages are the main use, and migrating old code is an
experiment. `SKETCH.md` is cut to a page around it. Rejected: languages
alone, which leaves out what curly and the second rs-slight already did,
rebuilding an existing system with that system as the judge.

**W17. No more rules until another project has used these, and that project
is curly.** *(User, 29 December 2026: "yes, agreed with curly", to the list
in `SKETCH.md`.)* The method grew by three rules from one run (W12 to W14),
and nothing has tried them. curly has the copied version of the workbench,
so installing the shared one there tries joining a project under way, and
the move SMOL would need too. Then `MODELS.md` is cut to a page. Rejected:
a64-slight first, whose process is its own and has less to swap out.
