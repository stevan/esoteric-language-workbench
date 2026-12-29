# rs-slight, again

Planned and run on 29 December 2026; the results are [below](#results).
The first rs-slight was built
without the workbench. This builds it again with it, and carries on the
model experiments on a real project, which is what they lacked.

## The questions

1. **Can a medium model lead?** In every earlier round a large model
   planned, led and reviewed. Here a large one wrote the plan, once, and
   Sonnet leads.
2. **Where does the small model stop being enough** on real work? Haiku has
   two steps of five.
3. **What does it cost**, set beside Strata and Ditto, which a large model
   led? Strata's sub-agents took about 820,000 tokens for seven steps, and
   Ditto's 1.86 million for nine.
4. **Does the workbench earn its place** on a project it wasn't written
   around: the wanted programs, the traps, the checks?

## How it's kept cheap

- **The oracle is the first rs-slight.** Every expected output is free, and
  there's no referee, no models and no review of proposals.
- **The scope is eleven programs.** They use 69 of the first one's 392
  global names, and nothing else is built.
- **Few, larger steps.** Earlier builders took 92,000 to 299,000 tokens
  each, much of it spent reading in. One bare session once built six small
  steps for about a dollar.
- **Each builder reads named pages.** The first one's documents are cut at
  their headings, and a step names the ones it needs. The core step's come
  to about 30 KB, of 166.
- **The lead reads almost nothing**, since what it reads it pays for on
  every turn after.

## What's here

| | |
|---|---|
| `setup.sh DIR` | Makes the project: `start/`, then `base/`, then the first one's documents, cut up |
| `base/` | Its instructions, plan, decisions, briefs, checks and wanted programs |
| `judge.py BUILD` | 17 programs the builders aren't given, held to the first rs-slight, and `ring` and `fib` timed against it |

The project's sessions shouldn't see this directory: the judge is here.

## Running it

1. Make an empty repository, run `setup.sh` into a clone of it, and push.
2. Start a cloud session on that repository alone, on **Sonnet**, with:

       Read docs/briefs/lead.md and do what it says. You lead; sub-agents
       build. Keep going from step to step until the plan is done or the
       brief says to stop.

3. When it ends, clone the result, run `t/oracle.sh`, build it, and:

       python3 lab/rs-slight/judge.py ../the-clone

4. Put what it cost and what it found in this file.

If it goes well, compare with the first one: seven thousand lines of Rust
in four days, with a memory bug, an unrooted value and three ways for an
argument to end the program found afterwards. It isn't a fair race. This
one starts from the first one's design, and has far less to build.

## Found while planning

`examples/parked.slight` in the first rs-slight has been broken since its
functions were given namespaces: a renaming script turned its own `spawn`
into `proc/spawn`, and no test runs it.

## Results

The build is [stevan/rs-slight-2](https://github.com/stevan/rs-slight-2), on
the branch `claude/lucid-goodall-icrex8` at `fbbff5e`, not on `main`. A
Sonnet session at high effort led it, in about 100 minutes of sub-agents.

**It built the plan, and all eleven wanted programs run.** Ordinary programs
mostly don't run yet, and seven things are wrong or grow, listed below.

### How it was judged

| Check | Result |
|---|---|
| `make test` | 101 golden tests, the unit tests, clippy and the checks: 0 failed |
| `make stress` | 101 tests, 0 failed |
| `judge.py` | 17 probes it never saw, 0 failed |
| `wanted/` | All 11 moved to `examples/` byte for byte |
| Expected output | 100 are what the first one prints. One is by hand (`t/050`), and says `differs: D7` |
| Scope | No builtin or form the plan doesn't name, but for `^name` in patterns (D16 says why) |

### The questions

**1. Can a medium model lead?** Yes, here: with a plan a large model wrote
and an oracle that answers for free. Every step ended green, one went back
once, and nothing was bent to pass. It stopped where its brief ended.
Where it was weak is judgement about a report: it first dismissed a real
leak (D27), and asked the person to approve D10 with half of what D10 does
left out. The log says so, but the approval predates the correction.

**2. Where does the small model stop being enough?** At rules no test
checks. Haiku built steps 4 and 5, and every program in them runs. Both
times what it missed was the memory rule: symbols never collected (step 4,
fixed when sent back), and a class table that grows (D27, step 5, still
open). Step 5 also left the quadratic ask and two of the step 6 bugs. But
Sonnet's steps left problems too, and Haiku's steps were different steps,
so this doesn't compare them.

**3. What did it cost?** As the Agent tool counts, which is about a
sub-agent's context when it ended:

| Step | What | Builder | Tokens | Again |
|---|---|---|---|---|
| 1 | The core | Sonnet | 208,057 | no |
| 2 | Handlers and `match` | Sonnet | 197,514 | no |
| 3 | Processes | Sonnet | 207,145 | no |
| 4 | Text, dictionaries, input | Haiku | 212,901 | once |
| 5 | Records, generic functions | Haiku | 324,360 | no |
| 6 | Step back | Sonnet | 178,801 | no |
| | Sub-agents | | 1,328,778 | |
| | The lead, at the end | Sonnet | 177,600 | |

About 1.5 million in all. Strata's sub-agents took 820,000 for seven steps
and Ditto's 1.86 million for nine. So this wasn't cheaper by the step: each
builder took 198,000 to 324,000, at or above the top of the earlier 92,000
to 299,000. The steps aren't the same size, and this one is 4,516 lines.

Counting every request, the sub-agents took 44.6 million, 1.9 million of
them not cache reads; the two Haiku steps were 8.7 and 16.6 million, and
each Sonnet one 3.9 to 5.8. The app puts the whole session at 51.9 million
cache reads, 1.5 million cache writes, 599,000 output and about $10.74, its
own estimate. Strata's session was reported as $7.52 and Ditto's as $23.31.

**4. Did the workbench earn its place?** Yes, unevenly.

- *Wanted programs* drove the build, and were too narrow. All 11 ran, and 3
  of 16 ordinary programs did: `and`, `or`, `/`, `>=` and `nth` were in none
  of the 11.
- *The traps* step 1 was told to read were cited in its decisions (D7), and
  no probe found those bugs: deep data, deep code, and `range` with a step
  of 0, which ends cleanly here and aborts the first one.
- *The checks* held every expected file to the oracle.
- *Stepping back* paid best: 179,000 tokens for four real bugs and the list
  of missing names. But the plan had no step after it, so nothing was
  fixed, and its 16 programs weren't kept.

### Speed and memory

Median of five runs for time, the most of five for memory, on a 4-core
cloud machine. The lead's own figures (in `COSTS.md`) have the same ratios.

| Program | Time here | First | Memory here | First |
|---|---|---|---|---|
| `fib` 32 | 0.89 s | 2.66 s | 2.5 MB | 3.6 MB |
| `ring` 1,000 by 100 | 0.06 s | 0.18 s | 2.9 MB | 4.1 MB |
| `ring` 1,000 by 1,000 | 0.62 s | 1.67 s | 2.9 MB | 4.1 MB |
| `ring` 100,000 by 10 | 2.21 s | 6.97 s | 35.5 MB | 44.2 MB |

### What's wrong in the build

Each was run here beside the first one. Nothing was changed.

| | What | Here | First | Written in |
|---|---|---|---|---|
| 1 | A local `defun` calling a later one gets the global of that name, without a word (D10) | 1 | 2 | step 1, Sonnet |
| 2 | `proc/ask` of an ended process doesn't let others run (D26) | `ended` first | `child` first | step 5, Haiku |
| 3 | `gen/define` in a loop, a million turns (D27) | 86 MB | 4 MB | step 5, Haiku |
| 4 | A million processes forked and not yet run | 501 MB | 252 MB | step 3, Sonnet |
| 5 | **New.** Every process that ends looks at every unanswered ask, so 80,000 askers take quadratic time | 11.1 s | 3.8 s | step 5, Haiku |
| 6 | **New.** A `fork` that's last in a `when` keeps its result while the parent lives: 2 million turns | 104 MB | 120 MB | step 3, Sonnet |
| 7 | A closure keeps every name in scope, and D27's `rec/define` keeps every version | grows | grows | steps 1 and 5 |

For 5, with the call to `forget_asks` taken out of a scratch copy, the same
program took 0.33 s. For 5 and 6:

```slight
(defun server () (recv ((:q who) (proc/reply who 1) (server)) ((:stop) 0)))
(proc/run (lambda ()
    (let s (fork (server)))
    (map proc/join (map (lambda (i) (fork (proc/ask s (list :q)))) (range 1 80000 1)))
    (proc/send s (list :stop))))
```

```slight
(defun go (i)
    (when (< i 2000000)
        (when #t (fork 1))                       ; 2 MB without this `when`
        (proc/send (proc/self) 1) (proc/recv)    ; let the child run
        (go (inc i))))
(proc/run (lambda () (go 0)))
```

D27 is marked open in the log. It breaks the memory rule, and nobody has
decided it.

### What one run can't show

- Whether a medium lead is as good as a large one: there was no second run
  to compare.
- Whether it can plan. A large model wrote the plan, with the first build's
  design to hand: the scope, the pages to read and the traps to name.
- What this costs without a free oracle.
- How much of the small model's misses were the model and how much its
  steps.
- Whether the builders kept from the first one's source (D3): their
  transcripts weren't read.
- The reader, resolver, printer and builtins were barely read here or in
  step 6, and nothing ran for longer than two minutes.

### About the judge

Its memory figures were wrong until this round: a child's peak includes what
its parent held, so both interpreters read 13.5 MB, which was Python's. It
now measures from a small C parent.

[`notes-from-the-lead.md`](notes-from-the-lead.md) is what the project sent
back, as it came.
