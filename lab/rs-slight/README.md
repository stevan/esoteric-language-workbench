# rs-slight, again

Planned 29 December 2026, not run yet. The first rs-slight was built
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
