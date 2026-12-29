# What the workbench could become

A sketch for discussion, 29 December 2026. Nothing here is decided and
nothing has been moved. It comes from reading this repository and its 49
branches, a64-slight, curly and rs-slight.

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
                    └ ─ ─ ─ ▶ rs-slight    (no visible trace of it)

                    ◀── nothing has come back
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

SMOL, Strata and Ditto exist only on branches here. `README.md` mentions
none of them.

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

I found no trace of the workbench in its files or commit messages: no
decision log, no plan of steps, no models, no referee. If it was used,
it was in the conversation. So it is evidence about working *without*
the written process, and it cuts both ways.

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

### What copying the template was like

- curly's first act was to bring the tree in "without the calculator".
  It still carries 29 files of this repository's experiments, which its
  own review said to remove.
- SMOL finished with `[Indentation, line width, naming.]` still in its
  `CLAUDE.md`.
- The interpreter guidance was written on 7 November and never merged.
  Anyone starting an interpreter from main, as rs-slight did six weeks
  later, would not find it.

## The sketch

**One sentence:** the workbench is where what one language teaches is
kept for the next one.

```
  esoteric-language-workbench/
  ├── README.md      what this is, the picture, how to start
  ├── method/        what we know            (read)
  │     process.md     the loop and its rules, short
  │     oracles.md     where right answers come from; pick one first
  │     shapes.md      compiler, interpreter, VM: what changes
  │     traps.md       bugs that recur across languages
  │     models.md      which model for what, one page
  ├── kit/           what a new language gets (copied)
  │     CLAUDE.md, docs/ skeletons, checks, runner, index, browser
  ├── example/       the calculator, a complete language using the kit
  └── lab/           experiments and their records (frozen)

          ┌────────── kit, method ──────────┐
          ▼                                 │
     a language ──── harvest: what changed, what broke ────▶ method, kit
```

Five ideas carry it:

1. **Separate the three projects.** The kit has only blanks, the
   calculator is a finished language, and the lab is history. A new
   language copies `kit/` and nothing else.
2. **Choose the oracle first.** It is the decision that most shaped each
   project. From strongest to weakest: an existing implementation, a
   referee in another host, models, a stress run that must agree, and
   answers by hand.
3. **Two weights.** A *light* kit is a short `CLAUDE.md`, a decision log,
   the traps, an oracle and golden tests. The *full* kit adds plan steps,
   proposal review, breakages, a fuzzer and the status table. rs-slight
   suggests the full process isn't always wanted, and starting light
   beats skipping it.
4. **A size limit on the handoff.** `CLAUDE.md` gets a cap that a check
   enforces. History goes to a log that isn't loaded.
5. **A harvest.** When a stretch of work on a language ends, one session
   asks what it changed in its checks, what it got wrong, and what rule
   it added, then brings that here. Each language records the kit version
   it started from.

**What I'd leave out:** a framework, a package to install, or a
generator for many host languages. Each language wrote its own compiler
or interpreter, and what carried over was the process and the tools.

## The branches

Apart from `main` and the one this is on, there are 47. All could go
once what's in them is safe. Tags keep every commit reachable without
the clutter.

| Branches | What they are | Suggestion |
|---|---|---|
| 2: `interpreter`, `exp-designer-record` | Finished learning that never reached main | Bring the documents in, then tag. The second has compiled binaries to leave out |
| 3: `exp-step0-clean`, `exp-designer-2`, `claude/nifty-davinci-xzl3c6` | SMOL, Ditto, Strata | SMOL looks worth its own repository; tag the others |
| 35: `build*`, `prop*`, `prep*`, `step*`, `interp-*`, `local-*`, the other `exp-*` | Experiment bases and runs | Tag under `lab/`, then delete |
| 1: `claude/trusting-gauss-1prgh2` | Early curly, with two commits curly doesn't have | Read them first (below), then delete |
| 6: `claude/magical-ritchie-kgsva3`, `claude/keen-gauss-jqn6g9`, `claude/wonderful-rubin-gu2ryy`, `step2-haiku`, `step3-haiku`, `step4-sonnet` | Already in curly's main or this one | Delete |

The two commits are plan notes on what an object is made of, including
your line "Expressiveness is the goal, and Scalar should not be a
Tensor." curly's later work on representations covers much of it, but
that direction isn't written down in curly.

## An order of work

Each step leaves `make test` passing.

1. **Rescue.** Merge the interpreter section and the designer record.
   Tag and remove branches.
2. **Separate.** Move files into `method/`, `kit/`, `example/`, `lab/`.
   The calculator's tests then test the kit.
3. **Harvest.** Take the general parts of curly's checks, index and
   browser, SMOL's documentation check, and the traps from all of them.
4. **Rewrite.** `process.md` corrected by the evidence above, `models.md`
   cut to a page, a README for the new shape.
5. **Prove it.** Use the kit for real. rs-slight's next feature, typed
   arrays, is a good trial of the light version: it needs semantic
   decisions, and a64-slight already has arrays to check against.

## Questions for you

1. **Who is it for?** I assumed you first, across your own languages,
   written so that others could use it. A template for strangers needs
   more explanation; a research project would put the lab at the centre.
2. **Is the model research finished?** I assumed so, and froze it.
3. **Did rs-slight use the workbench?** If it did, how? If you set it
   aside on purpose, the reason matters more than anything I inferred.
4. **Are two weights right**, or one lighter process that grows?
5. **SMOL**: its own repository, or a tag?
