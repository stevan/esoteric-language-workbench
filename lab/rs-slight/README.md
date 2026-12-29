# rs-slight, again

Planned and run 29 December 2026: [the results](#the-results) are below.
The first rs-slight was built without the workbench. This builds it again
with it, and carries on the model experiments on a real project, which is
what they lacked.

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
| `notes-from-the-build.md` | What the build sent back, as it wrote it |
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

## The results

Judged the same day, from `claude/lucid-goodall-icrex8` in
[stevan/rs-slight-2](https://github.com/stevan/rs-slight-2) at `fbbff5e`;
its `main` has only the plan. A large model judged it and wrote this.

**All eleven wanted programs run, and all 17 of the judge's probes agree
with the first rs-slight.** The language underneath is sound and narrow:
its own review wrote 16 ordinary programs, and 3 ran as written.

### The checks

| Check | Result |
|---|---|
| `make test` | passes: 101 golden tests, the Rust tests, clippy |
| `make stress` | **2 of 101 fail here**, on time and not on output: `018-deep-recursion` takes 56 s and `019-deep-lists` 66 s, run together, against a limit of 60. The build doesn't say how long they took on its machine. A shorter form of 018 took 1.5 s after step 1 and 2.4 s at the end, so each step ate some of the margin |
| Collecting before every step, which the build didn't try | 90 of 101 print what they should; the other 11 didn't finish in 20 s |
| `judge.py` | 17 of 17 |
| `wanted/` moved and not changed | yes: every file's git hash is the same in `examples/` |
| Expected output by hand | one test, `050-code-too-deep`, and it says why (`differs: D7`). The other 100 match the first rs-slight |
| Nothing built that the plan doesn't name | nearly: `proc/dead-letter` is in, from a reference page, with no decision. `^name` is too, with one (D16) |

### The four questions

**1. Can a medium model lead?** Yes, a plan that a large one wrote. Sonnet
took it to the end in under two hours, stayed inside the limit on tokens,
stopped where its brief said to, and reported its own mistakes. It sent a
step back that had passed its tests and broken a rule. Where the brief left
it to judge, it was weaker:

- It marked a builder's report of a leak wrong after trying one way in. The
  leak was real, and the last review found it.
- It asked Stevan to approve D10 with a wrong account of what D10 does.
- It reported three times the first one's speed without noticing that the
  two are compiled differently (below).
- It kept the review's findings and not its 16 programs, so nobody can run
  them again.

**2. Where does the small model stop being enough?** Not at building. Both
of Haiku's steps passed the oracle, and one was the largest after the core.
It stopped at what no test asks: whether something is held for ever, how
the cost grows, whether a size is checked first. Of the seven faults known
in the finished build, four are from Haiku's two steps and three from
Sonnet's three, and the leak that was sent back was Haiku's too. The plan
is partly to blame. It gave Haiku `proc/ask`, which is work on the
scheduler, and symbols, which are work on the collector, and `MODELS.md`
says to delegate neither.

**3. What does it cost?** No less than a large model leading, counted in
tokens:

| | Steps | Sub-agents' tokens | A step |
|---|---|---|---|
| Strata, led by a large model | 7 | about 820,000 | 117,000 |
| Ditto, the same | 9 | about 1,860,000 | 207,000 |
| This, led by Sonnet | 5 and a review | 1,328,778 | 221,000 |

By step, from its `docs/COSTS.md`:

| Step | Model | Tokens | Tool uses | Minutes | Sent back |
|---|---|---|---|---|---|
| 1. The core | Sonnet | 208,057 | 31 | 19 | |
| 2. Handlers and `match` | Sonnet | 197,514 | 33 | 20 | |
| 3. Processes | Sonnet | 207,145 | 40 | 11 | |
| 4. Text, dictionaries, input | Haiku | 212,901 | 65 | 10 | once |
| 5. Records | Haiku | 324,360 | 74 | 17 | |
| 6. The review | Sonnet | 178,801 | 43 | 20 | |

| Model | Steps built | Tokens | A step |
|---|---|---|---|
| Sonnet | 3 | 612,716 | 204,000 |
| Haiku | 2 | 537,261 | 269,000 |
| Sonnet, reviewing | | 178,801 | |

These are the Agent tool's figure, about the size of a builder's context
when it ended. The build also counted every request: 44.6 million in all,
1.9 million of them not cache reads, with 3.9 to 5.8 million for a Sonnet
step and 8.7 and 16.6 million for Haiku's. On that count Haiku saves money
only if its tokens cost less than about two fifths of Sonnet's. The lead's
own tokens aren't in any of these. The app showed its context at 177,600 of
400,000 when it ended. Nobody recorded a price, so none is given.

**4. Does the workbench earn its place?**

- **The oracle did, most of all.** By the build's account it caught
  a runner that dropped arguments and a wrong hint between builders. It made 100 of 101 expected
  outputs free.
- **The step back did.** For 179,000 tokens it found four faults and said
  the language was too narrow, with every check green.
- **The traps did where the plan named them.** Step 1 was told to read
  three. Deep nesting is handled everywhere it was tried, and the heap has a
  test with uneven steps, as the page on growing memory asks. Step 4 was
  told to read none, and built `str/format-num` with the fault that
  `size-arithmetic` describes.
- **The wanted programs did half their work.** They set what to build, and
  D4 made them the limit too. All eleven came from the first rs-slight, and
  none uses `and`, `or`, `/`, `>=` or `nth`.

### Speed and memory

The median of seven runs, three for the largest ring, taken in turn on one
4-core cloud machine; memory is the most any run took. The first one is
built to be small (`opt-level = "s"`) and the second to be fast, so each was
built both ways:

| Program | First, as it ships | First, for speed | Second, for size | Second, as it ships |
|---|---|---|---|---|
| `fib` 32 | 3.47 s, 3.7 MB | 2.65 s | 1.98 s | 1.14 s, 2.4 MB |
| `ring` 1,000 by 1,000 | 2.47 s, 4.1 MB | 1.91 s | 1.24 s | 0.82 s, 2.9 MB |
| `ring` 100,000 by 10 | 9.72 s, 44.2 MB | 8.40 s | 3.87 s | 3.20 s, 35.5 MB |

So about three times as fast as they ship, which is what its `COSTS.md`
says, and **about twice as fast built alike** (1.75 to 2.6 times). Part of
that is having less to do: the first one also counts a process's share of
steps and keeps what a stack trace needs. Memory is a fifth to a third
less, and hardly depends on the flags.

It isn't always better. A process forked and not yet run takes more: 200,000
of them, 65 MB here and 49 MB in the first. A child's result that nobody
joined does too: 300,000 of them, 125 MB and 75 MB. On the other side,
names made while running are collected here and not in the first, where
300,000 turns of `code/parse` take 92 MB against 2.6.

### The library

`docs/SKETCH.md` had three questions about it, for this round to answer:

- **Did anyone take a program from it into `wanted/`?** Four of the eleven,
  and the planner took them. No builder added one, and D4 gave them no
  reason to. The review used six of its tasks to show how narrow the result
  was, which may be the better use of them.
- **Did a trap stop a bug, or was it read after?** Two of the three that step
  1 was told to read did. The third, `size-arithmetic`, was met again in
  step 4, whose builder wasn't told to read it.
- **Did anything come back?** One file of nine notes on the method, and
  nothing for the library itself.

Prior art wasn't used, which says little: this project had the first one's
documents.

### Problems in rs-slight-2

Each was run on both. Nothing there was changed. 1 to 4 are its own
review's and still stand; 5 to 7 are new.

1. **A local function that calls a later one gets the global of that name**
   (step 1, D10). It prints 1, and the first one 2:
   `(defun b () 1) (defun f () (defun a () (b)) (defun b () 2) (a)) (print (f))`
2. **`proc/ask` of an ended process doesn't let the others run** (step 5).
   A loop that retries starves them.
3. **`gen/define` in a loop grows** (step 5): a million turns that switch
   between two arities take 86 MB, and 3.7 in the first. `rec/define` with
   slots that change grows in both.
4. **A process forked and not yet run is large** (step 3): a million take
   501 MB.
5. **Asks cost by how many are waiting** (step 5). When any process ends,
   `forget_asks` in `src/sched.rs` looks through every unanswered ask.
   With a server holding all its clients' asks, 20,000 clients take 0.7 s,
   40,000 take 3.7 and 80,000 take 12.8; the first takes 1.1, 4.0 and 7.5.
   With that one scan taken out of a copy, 80,000 take 0.42 s.
6. **`str/format-num` builds the text before checking its size** (step 4),
   against D7. A width of 1,000,000,000 takes 956 MB and 13 s, and then says
   `too-long`. The first one has no limit there, and takes 1.9 GB.
7. **`make stress` has no room left** (step 1): see the checks above.

Also, `docs/COSTS.md` should say that the two are compiled differently.

**Looked for and not found:** anything the collector misses, or anything
else that grows. Loops of 20,000 turns and of 300,000 or 400,000 took the
same memory to within 0.2 MB: errors caught inside processes, asks of
processes that die, late and repeated replies, runs that fail or deadlock,
generators, dictionaries, parsing, records. The heap never gives memory
back after a peak; that's from reading `src/heap.rs`.
**Not looked at:** the resolver and the reader, a program waiting at a
terminal, and anything longer than half a minute.

### What the build taught that it didn't send

`notes-from-the-build.md` is what it sent: nine lessons, no trap, program or
page of prior art. One is wrong in a detail. The runner that dropped
`; args:` was this directory's, in `base/t/`, and not the one every project
starts with. It's fixed here. It also worked around these, and didn't say:

- **The kit contradicted itself.** D5 said an uncaught error's stack trace
  isn't wanted, and the oracle check demanded it. The first builder changed
  the check (D13).
- **A test was kept short to fit `make stress`**, and says so in a comment
  (018). It still doesn't fit.
- **The review's programs were lost**, though they're the best list there is
  of what to build next.
- **No trap is mentioned that the plan hadn't named**, in its decisions, its
  tests or its commits. Whether a builder looked can't be seen from here.

### What one run can't show

- **Which model caused what.** Haiku had different steps from Sonnet, later
  ones, on code it hadn't written. Faults by model here are a count, not a
  rate. The same step built by both would say more.
- **That Sonnet leads well in general.** It led a plan that left little
  open, for a language that existed, with an oracle for every answer.
- **That it's cheaper or dearer.** Strata and Ditto are other languages, and
  compile to C. The tokens are comparable only roughly, and there's no price.
- **That the workbench caused the result.** Nobody built the same thing
  without it. The first rs-slight did far more, from nothing.
- **How it lasts.** Nothing here ran for hours, or was used by anyone.
