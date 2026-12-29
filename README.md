# esoteric-language-workbench

A way of building programming languages with an AI agent as the builder
and a person as the designer, and the tools it needs. What one language
teaches is kept here for the next one.

It began as the process behind
[a64-slight](https://github.com/stevan/a64-slight), a Lisp compiled to
native code. It has since been used for
[curly](https://github.com/stevan/curly), a subset of Perl, and
[SMOL](https://github.com/stevan/smol), a small object model.

## The picture

```
  workbench/    shared: method, tools and a library   ⇄  every project
  start/        what a new project begins with        →  becomes its own
  example/      the calculator, a finished language using both
  lab/          experiments: which AI model can do what
  docs/         this repository's own decisions and plans
```

The first two are what a project gets. `workbench/` stays the same
everywhere: a project updates it with one command, and a check fails if
it's edited there. The files from `start/` belong to the project from then
on.

## Using it

You need Python 3, git, and whatever your language is built with. From a
clone of this repository, for a new language:

```bash
python3 workbench/tools/sync.py start ../my-language
```

Then, in `../my-language`:

1. Fill in the blanks, which are written `[fill: ...]`. `make checks` says
   how many are left.
2. Decide what the language is for and where its right answers come from.
   Those are the first entries in `docs/DECISIONS.md`, and they're yours,
   not the agent's.
3. Write five to ten programs you'd want to write in it, in `wanted/`.
   They're how you'll know whether it's useful, and the library has some
   to choose from.
4. Set `EXT` and `build` at the top of `t/run.sh`, and the same names in
   `t/checks.py`.
5. Build step 0, the smallest program that runs end to end. From then on
   the loop in `workbench/method/PROCESS.md` runs.

For a project that's already under way, this adds the shared folder and
nothing else:

```bash
python3 workbench/tools/sync.py install ../my-project
```

Later, in the project, this brings in what's new:

```bash
make workbench-update
```

A project with no such target can run
`python3 workbench/tools/sync.py update`.

What a project learns comes back too. It puts it in `to-workbench/`, and
here, in this repository, this brings it in to be reviewed:

```bash
python3 workbench/tools/sync.py collect ../my-language
```

## Reading it

- [`workbench/method/PROCESS.md`](workbench/method/PROCESS.md): the
  method, and why each part of it is there. Start here.
- [`workbench/library/`](workbench/library/README.md): programs a language
  might run, prior art, and bugs that keep turning up.
- [`example/calculator/`](example/calculator/): the method, worked, on a
  small language.
- [`lab/README.md`](lab/README.md): the experiments and what they found.
- [`docs/SKETCH.md`](docs/SKETCH.md): what it's for, what has held
  up, what's still a guess, and what's next.
- [`docs/DECISIONS.md`](docs/DECISIONS.md): what's been decided about the
  workbench itself.

`make test` runs the calculator's tests and the shared tools' own.

## Licence

Copyright (c) 2026 Stevan Little. Released under the MIT License; the
text is in [`LICENSE`](LICENSE).
