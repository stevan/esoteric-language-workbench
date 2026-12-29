# What the workbench could become

A sketch for discussion, 29 December 2026, updated with Stevan's first
answers. It comes from reading this repository and its 49 branches,
a64-slight, curly and rs-slight.

**Settled so far**, by Stevan:

- SMOL has its own repository, [stevan/smol](https://github.com/stevan/smol)
  (done).
- Copying the repository didn't work, and more use would mean more
  divergence.
- The model experiments are ongoing.

- The shared parts are shared, in a folder with an update command
  ([W2 and W3](DECISIONS.md)).

**Not settled:** what the workbench is for: languages, or also migrating
legacy code. Everything below on that is my proposal.

**Done:** steps 1 to 3 of the order of work, but for the collection of
bugs that recur, and the update command of step 5. So "The picture" and "The branches" describe how it was before,
and paths there are as they were then.

I read the process documents, instructions, history, checks and reviews
closely. I searched the big logs (curly's documents alone are 2.3 MB)
and did not read them through.

## The picture

Today three projects share one set of files:

```
                 esoteric-language-workbench (main)
   ┌──────────────────┬───────────────────┬────────────────────┐
   │ a TEMPLATE       │ a LANGUAGE        │ a RESEARCH RECORD  │
   │ "# [name]", fill │ the calculator,   │ which model can do │
   │ in the brackets  │ steps 0 to 5      │ what; exp/         │
   └────────┬─────────┴─────────┬─────────┴──────────┬─────────┘
            └── CLAUDE.md, DESIGN, PLAN, DECISIONS ──┘
                 are the first two at once
```

And lessons only flow one way:

```
 a64-slight ──▶ workbench ──▶ curly        (476 commits of process growth)
                    │   ╲───▶ SMOL, Strata, Ditto   (on branches)
                    │
                    ◀── nothing has come back

 a64-slight ─ ─ (read in the chat) ─ ─ ▶ rs-slight   (workbench not used)
```

Those are the two problems to fix. The rest follows from them.

## What the evidence says

### The seven languages

| Language | Shape | Where the right answers come from | Outcome |
|---|---|---|---|
| a64-slight | Lisp to native code | Python models, hand | 456 commits, decisions to D301, 350 golden tests |
| calculator | expressions to C | models and a referee | 5 steps, 46 tests; the experiments' subject |
| Strata | variables as histories, to C | models, hand | green, and too strange to use |
| Ditto | value semantics, to C | models; a referee and fuzzer added late | green, practical |
| SMOL | object model, interpreter in TypeScript | hand; a Perl sketch as the guide | 9 steps, finished |
| curly | Perl subset to C | perl itself, patched or translated where needed | 476 commits in 15 days, 4,393 golden tests |
| rs-slight | Lisp interpreter in Rust | hand; each core test run again under collector stress | 66 commits in 4 days, 181 Rust tests plus tests in Slight |

Strata and Ditto exist only on branches here, as SMOL did until it moved.
`README.md` mentions none of the three.

### What held everywhere it was used

- Expected output from something other than the implementation.
- A working language at the end of every step.
- A numbered log of who decided, why, and what was rejected.
- Proposing semantics before building them.

### What the workbench says that later work contradicts

1. **"Code review by another model didn't matter as much"**
   (`PROCESS.md`). In curly it mattered a great deal. Its `TRAPS.md` has
   733 programs where the obvious implementation is wrong. By section
   heading, 317 were found while proposing a step, 282 by a reader who
   wasn't the author, and 38 while building. The difference from
   a64-slight is probably that curly's reviewer had an oracle to hand and
   one narrow job: find a program that runs and prints the wrong thing.
2. **"Status is one dense paragraph, updated every step."** This does not
   scale. curly's `CLAUDE.md` reached 169 KB, loaded into every session,
   86% of it Status. A review cut it to 18 KB; nine days later it was
   31 KB. a64-slight's is 69 KB today, 45 KB of it Status.
3. **"Read first, in this order."** In curly that list came to about
   384,000 tokens. It became "which file answers which question; grep
   first", with a generated index.
4. **Build with the small model.** The experiments support it, on small
   steps with complete checks. The real projects didn't do it: curly's
   commit trailers name Fable 301 times, Opus 107 and Sonnet 3.
   (Trailers may miss sub-agents.) `MODELS.md`, the longest document
   here, is so far untested advice.

### What that missed

*Added after a review of curly that Stevan asked for in December.* The
list above and the one below count what curly's checks caught, and take
that for success. The review looked at what the language can do, and found
it correct and too narrow: it refused or faulted on ordinary Perl, and its
type system had been built before anyone could `sum` a list. The rules
that made it correct also made refusing the easy way out, and some of them
came from here.

So the 733 traps are evidence twice over: the review of a step works, and
nothing said when to stop. The method now has something that speaks for
the programmer ([W7 and W8](DECISIONS.md)). What's taken from curly below
should come with that, and not before it.

### What curly invented and the workbench lacks

- **An existing implementation as the oracle**, with test kinds for
  where the two may differ: `same`, `dies`, `fault`, `refused`.
- **Adversarial review of the proposal**, before the build.
- **Breaking it on purpose.** 39 scripts damage the implementation and
  see whether a test notices. Step 3 was broken 68 ways, which led to
  seven new tests.
- **Tests for the checker itself**: files it must pass or must fail.
- **A fuzzer across features.** Its module version found two wrong
  answers in its first 200 programs.
- **One table of where each step stands**, with a check holding the
  prose to it. Before it, the same fact was in five places and three
  were wrong.
- A better decision browser than the one here.

It also paid for this. `make test` was measured at 14 minutes on a busy
machine. Parallel sessions took the same decision numbers, and at least
five commits exist to renumber them.

### What rs-slight shows

It was built without the workbench. That wasn't a judgement on it: a
conversation about ts-slight moved quickly from sketches to building the
whole thing. Some of the ideas reached it through a64-slight, which the
session was pointed at. Stevan plans to redo it with the workbench.

So it is evidence about working *without* the written process, and it
cuts both ways. It also says something about starting: the workbench has
to be easy to pick up in the middle of a conversation, because that is
when a project turns out to be one.

**It did well**, quickly, and has things worth taking:

- Design documents that open with a picture and build up in layers.
- "Things that have gone wrong before" and "What the owner cares about"
  in a `CLAUDE.md` of under 6 KB.
- Every `; => value` example in the language guide is run as a test.
- Cost measured in machine steps, which don't vary between runs.

**It also repeated known mistakes.** Its timer tests wait on real time,
though a virtual clock is one of the workbench's oldest rules. And
several bugs fixed on its third day are of kinds the other projects had
already met:

| Kind of bug | Where it has appeared |
|---|---|
| A size checked too late, or with arithmetic that wraps | a64-slight and rs-slight, both in `str/repeat`; curly, in `$#a =` |
| Deep nesting runs off the host's stack | calculator, interpreter variant, curly, rs-slight |
| A user's name found on the host's objects (`toString`) | calculator, a64-slight |
| Memory that grows with constant live data | a64-slight, rs-slight |
| A byte order mark nobody decided about | interpreter variant, curly |

That table is the best argument I found for the workbench existing. No
single language can build it, and it would have been worth reading on
day one of rs-slight.

### What copying was like

- curly's first act was to bring the tree in "without the calculator".
  It still carries 29 files of this repository's experiments, which its
  own review said to remove.
- SMOL finished with `[Indentation, line width, naming.]` still in its
  `CLAUDE.md`.
- The interpreter guidance was written on 7 November and never merged.
  Anyone starting an interpreter from main, as rs-slight did six weeks
  later, would not find it.

What diverged is narrower than it looks. Compared with the original,
curly's copy shows three different fates:

| What was copied | What happened to it | So it should be |
|---|---|---|
| The method documents | One line changed | Shared, and never edited in the project |
| The checks | The common ones barely changed, but for the referee's; 52 functions of curly's own were added in the same file | Shared, with the project's own checks in a file beside them |
| `CLAUDE.md`, the decisions, the plan | Rewritten completely | Created once, then the project's |

## The sketch

**One sentence:** the workbench is where what one project teaches is kept
for the next one.

```
  esoteric-language-workbench/
  ├── README.md      what this is, the picture, how to start
  ├── workbench/     what every project has            (shared)
  │   ├── method/      the loop and its rules, short
  │   │               where right answers come from; pick one first
  │   │               compiler, interpreter, VM: what changes
  │   │               bugs that recur across projects
  │   │               which model for what, one page
  │   └── tools/       checks, index, decision browser
  ├── start/         CLAUDE.md and docs/ skeletons     (created once)
  ├── example/       the calculator, a complete language using all this
  └── lab/           the model experiments: records, briefs, judges

          ┌───────── method, tools: update ────────┐
          ▼                                        │
      a project ── harvest: what changed, what broke ──▶ method, tools
          │                                        ▲
          └──── real steps to experiment on ──▶ lab ┘
```

Five ideas carry it:

1. **Separate by who owns it.** Shared files are the workbench's. The
   starting files become the project's. The calculator is a finished
   language, and the lab is its own thing.
2. **Choose the oracle first.** It is the decision that most shaped each
   project. From strongest to weakest: an existing implementation, a
   referee in another host, models, a stress run that must agree, and
   answers by hand.
3. **Two weights.** *Light* is a short `CLAUDE.md`, a decision log, the
   traps, an oracle and golden tests. *Full* adds plan steps, proposal
   review, breakages, a fuzzer and the status table. Light has to be
   quick enough to add to a project already under way.
4. **A size limit on the handoff.** `CLAUDE.md` gets a cap that a check
   enforces. History goes to a log that isn't loaded.
5. **A harvest.** When a stretch of work ends, one session asks what the
   project changed, what it got wrong and what rule it added, and opens a
   pull request here. Lessons won't return unless something carries them.

### How a project would use it

The shared files have to work in four places: a cloud session, a Mac,
`make test`, and a git hook. That rules more out than I first thought.

| Way | For | Against |
|---|---|---|
| Copy the repository | Simple | Tried. Nothing comes back, and it drifts |
| Claude Code plugin | Commands like *propose* and *review*; updates | Its files aren't offered to `make` or a git hook. Cloud sessions don't pick up a marketplace that a repository declares; it has to be added to the claude.ai account |
| Git submodule | An exact version, one source | Easy to get wrong, and an extra clone in every session |
| **Shared folder, updated by a command** | Plain files, works in all four places | Needs a small update script |

I'd take the last one:

```
  my-language/
  ├── CLAUDE.md, docs/        yours
  ├── t/checks_local.py       your own checks
  ├── .claude/skills/         propose, review, break-it, harvest   (shared)
  └── workbench/              method and tools, with a VERSION     (shared)
```

`make workbench-update` fetches a newer version. A check fails if a
shared file was edited in place, and says to put the change in your own
file or send it here. That check is what copying lacked: it turns quiet
divergence into a decision. A plugin could still be added later for the
commands alone.

This is a design, not something tried. rs-slight's redo would test it.

### Beyond languages: migrating legacy code

curly is already close to a migration. It rebuilds the behaviour of an
existing system, with that system as the judge:

| In curly | In a migration |
|---|---|
| perl is the oracle | The old system is |
| Never write what perl does from memory: run it | The same, for the old system |
| `SURFACE.md`: In, Fault, Later or Cut, for each construct | The same, for each feature |
| `DIFFERENCES.md`: what a user would notice | The release notes, kept true by a check |
| The census: other people's programs, run both ways | Recorded real traffic, run both ways |
| A fuzzer holding both to the same answers | The same |

What curly never had to face:

- **State.** perl's answer depends on its input. A legacy system's also
  depends on a database, a clock and other services, so record and replay
  stops being optional.
- **Bugs people rely on.** Each needs a decision: keep, or change and say
  so. The log suits that, but there may be thousands.
- **A live cutover.** Two systems running side by side, with data moving
  between them. Nothing here says anything about that.

So the general core would be the oracle, the decision log, proposals,
adversarial review, breaking it on purpose, and the handoff. Languages
would be one use of it and migration another. I wouldn't restructure for
that on theory: try one small migration, and move into the core only what
both turn out to need. Until then the layout above serves languages and
closes nothing off.

### The lab, now that it's ongoing

- **Test the advice on real steps.** The calculator showed what small
  models can do on small steps, and the real projects never relied on it.
  The next rounds should take a step from a real project.
- **rs-slight gives a baseline.** Its first version was built without the
  process, so a redo can be set beside it: time, bugs and size. It won't
  be a fair race, because the second attempt knows the design.
- **Runs don't stay as branches.** 35 of the 47 branches here are
  experiment runs. A run gets a branch while it's going and a tag when
  it's judged, and its record goes in `lab/`.

**What I'd leave out:** a framework, or a generator for many host
languages. Each language wrote its own compiler or interpreter, and what
carried over was the process and the tools.

## The library (proposed)

*Stevan's idea, 29 December 2026: a collection of example programs, each
with what it exercises in a language, and the background files grown into
"a database of pointers to prior-art", with new projects sending back
updates. The shape below is my proposal; nothing is built.*

```
  workbench/library/
  ├── programs/     tasks a language might be asked to do
  │     word-count/
  │       task.md       what it does, what it needs, where it came from
  │       input         what it reads
  │       output        exactly what it prints
  │       smol.smol  curly.pl  ...   how other languages wrote it
  ├── prior-art/    a page for each thing someone read
  │     misty.md  join-calculus.md  chez-one-shot-continuations.md ...
  └── traps/        bugs that recur, each with where it was met
```

The material exists. a64-slight, curly, SMOL and rs-slight have about 150
example programs between them, and three have background files with notes
worth keeping.

### A program is a task, not a source file

SMOL and curly both have a word counter. curly's splits a text; SMOL's
starts from a list of words somebody already split, because SMOL has no
`split`. The two sources don't show that anything was avoided. One shared
task would: *read this text, print each word and its count*.

So the entry is the task, with its input and exact output, which work in
any language. The sources beside it are there to compare.

```
title:   Count the words in a text
kind:    text            ordinary, or a showpiece, or a benchmark
needs:   read stdin, split a string, a map, sort by value, padded output
from:    curly (wordfreq), SMOL (16-words)
```

What that gives:

- **A menu for `wanted/`.** A new project browses by `kind` and `needs`,
  and the person picks. The picking stays theirs (W7): the library widens
  what they think of, and doesn't choose.
- **An independent answer.** Once two languages print the same output, a
  third has an expected output that came from neither itself nor a model.
- **A way to choose the next step.** With `needs` written down, "what would
  a map get running?" is a search.

### Prior art is a page for each thing read

The best notes in a64-slight's background say what a thing is, what's like
and unlike it, which ideas were taken, which weren't, and why. The page
keeps that and adds what makes it findable:

```
title:   The join calculus
about:   concurrency, waiting for several messages
read:    2026-10, for a64-slight
source:  Fournet and Gonthier, 1996; JoCaml; Polyphonic C#
used by: a64-slight, not in the core (D8, D276); as a library, perhaps
```

One rule matters more than the format: **a page is written by someone who
read the thing, and says when and which version.** An agent asked to "add
prior art" can produce a convincing list from memory, and a wrong pointer
is worse than none.

A project's `BACKGROUND.md` stays, and gets shorter: its own history and
what it parked, with links into the library.

### Sending things back

Today "make the change in the workbench" is advice, and curly shows what
happens to advice. A session working on a language usually can't write to
this repository. But this one can read any public project, which is how
curly's tools came back. So the project offers, and the workbench collects:

```
  in the project                       in the workbench
  to-workbench/                        sync.py collect ../curly
    library/prior-art/misty.md   ───▶    lists what each project offers,
    library/programs/log-append/         copies in what's chosen,
    tools/checks.py                      and it's reviewed as a pull request
```

`make checks` in the project says "3 things to send back". When the next
update brings them in, it says they can go. It would work for tools and
the method too, not only the library.

### Starting small

Ten or so programs that at least two languages already have, the
prior-art pages worth moving from a64-slight and curly, and the five
recurring bugs from the table above. Enough for rs-slight's redo to use,
which will say whether the shape is right. If the library grows past a
megabyte or so, it can stop being copied into every project and be looked
up instead.

## The branches

Apart from `main` and the one this is on, there are 47. All could go
once what's in them is safe. Tags keep every commit reachable without
the clutter.

| Branches | What they are | Suggestion |
|---|---|---|
| 2: `interpreter`, `exp-designer-record` | Finished learning that never reached main | Bring the documents in, then tag. The second has compiled binaries to leave out |
| 3: `exp-step0-clean`, `exp-designer-2`, `claude/nifty-davinci-xzl3c6` | SMOL, Ditto, Strata | SMOL's whole history is in stevan/smol, so delete it; tag the others |
| 35: `build*`, `prop*`, `prep*`, `step*`, `interp-*`, `local-*`, the other `exp-*` | Experiment bases and runs | Tag under `lab/`, then delete |
| 1: `claude/trusting-gauss-1prgh2` | Early curly, with two commits curly doesn't have | Read them first (below), then delete |
| 6: `claude/magical-ritchie-kgsva3`, `claude/keen-gauss-jqn6g9`, `claude/wonderful-rubin-gu2ryy`, `step2-haiku`, `step3-haiku`, `step4-sonnet` | Already in curly's main or this one | Delete |

The two commits are plan notes on what an object is made of, including
your line "Expressiveness is the goal, and Scalar should not be a
Tensor." curly's later work on representations covers much of it, but
that direction isn't written down in curly.

## An order of work

Each step leaves `make test` passing.

1. **Rescue (done).** Merge the interpreter section and the designer record.
   Tag and remove branches.
2. **Separate (done).** Move files into `workbench/`, `start/`, `example/`
   and `lab/`. The calculator's tests then test the shared tools.
3. **Harvest (done, but for the traps).** With W7 and W8 in place, take the general parts of curly's checks, index and
   browser, SMOL's documentation check, and the traps from all of them.
4. **Rewrite.** `process.md` corrected by the evidence above, `models.md`
   cut to a page, a README for the new shape.
5. **Make it usable.** The update command and the check on shared files
   (done), and the first skills.
6. **Prove it.** Redo rs-slight with it, light version first, and harvest.
7. **Then try a small migration**, and see what the core really is.

## Questions still open

1. **Is the scope right?** "Building something with an agent, against an
   independent source of truth", with languages first and migration as an
   experiment. Or is that too broad?
2. **Are two weights right**, or one light process that grows?
3. **Which legacy code** would make a good first migration? Small, with
   behaviour you can run and record, is what matters.
