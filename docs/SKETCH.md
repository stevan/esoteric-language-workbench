# What the workbench is for

**Build something with an agent against an independent source of truth, and
keep what each project teaches for the next.** ([W16](DECISIONS.md))
Languages are the main use. Migrating old code is an experiment.

## The picture

```
 a64-slight ──▶ the workbench, copied ──▶ curly, SMOL
 where the      (all of it in docs/)          │
 process began        │                       │ tools and lessons, brought
                      ▼                       │ back by hand (W9)
                the workbench, shared ◀───────┘
                (workbench/, W2 and W3) ◀──▶ rs-slight-2
```

ts-slight and the first rs-slight were built without it. rs-slight-2 is the
only project so far to use the shared folder and send something back.

## What has held up

- **Choose the oracle first.** Where the right answers come from shapes a
  project more than anything else. In rs-slight-2, an existing
  implementation gave 100 of 101 expected outputs for nothing, and let
  smaller models build.
- **Someone who didn't build it looks at it.** The faults that matter were
  there with every check green: curly's narrowness, and seven in
  rs-slight-2.
- **Something speaks for the programmer.** `wanted/` does, but it becomes
  the limit of what's built, so it needs variety (W12, W15).
- **A trap works when the step names it**, and not by being in a folder
  (W13).
- **Files that are shared, and never edited in the project.** Copies
  drifted, and nothing came back from them until someone went to get it.
- **Bringing lessons back is a job someone has to start.** The best ones
  came from a session asked to look.

## What's still a guess

- **Starting a new language with it.** rs-slight-2 had a finished design, an
  oracle, and a kit of its own.
- **Joining a project under way**: `sync.py install` is there, and no real
  project has used it.
- **How much method a project needs.** rs-slight-2 ran on about 1,800 words,
  and its lead was told not to read the 7,000 in `workbench/method/`. That
  suggests one light process that grows, and not two weights.
- **Which model for what.** `MODELS.md` rests on few runs, and is longer
  than it should be.
- **Migration.** rs-slight-2 was a small one: an old system as the judge,
  and differences logged as decisions. What its sample of programs didn't
  cover was dropped, or changed without a word. It says nothing about live
  data, or about moving users over.

## What's next

Agreed, in this order ([W17](DECISIONS.md)):

1. Add no more rules until another project has used these.
2. Install it in curly, which has the copied version, so this tries moving
   from that to the shared one.
3. Cut `MODELS.md` to a page.

The first sketch, with the evidence from seven languages, is
[in the history](https://github.com/stevan/esoteric-language-workbench/blob/a8c8c968ec8c4a49ebcf9377a6b8ff7d1b4a1303/docs/SKETCH.md).
The runs are in [`lab/`](../lab/README.md).
