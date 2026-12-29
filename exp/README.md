# Experiments

The rounds that ask who can do which part of the process. What they add
up to is in [`docs/REPORT.md`](../docs/REPORT.md) and
[`docs/MODELS.md`](../docs/MODELS.md).

| Experiment | Where |
|---|---|
| Building, modelling and proposing the calculator's steps, by three model tiers | `docs/MODELS.md` |
| The same on a local model | [`local/`](local/README.md) |
| An interpreter instead of a compiler | [`interpreter/`](interpreter/README.md) |
| An agent designing a language alone | [`designer/`](designer/README.md) |

## The branches are tags

Each run and each base had a branch. On 29 December 2026 they became
tags, so every commit is still here:

    git fetch --tags
    git switch --detach lab/step2-haiku

A branch the records call `NAME` is the tag `lab/NAME`, with these
exceptions:

| Branch | Now |
|---|---|
| `claude/nifty-davinci-xzl3c6` | `lab/strata`, the language Strata |
| `exp-designer-2` | `lab/ditto`, the language Ditto |
| `exp-step0-clean` | `lab/exp-step0-clean` is commit `4f6563e`, the base the records mean. SMOL was later built on that branch, and is [stevan/smol](https://github.com/stevan/smol) |

A new run gets a branch while it is going, and a tag when it's judged.
