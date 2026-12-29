# Experiments

The rounds that ask who can do which part of the process. What they add
up to is in [`REPORT.md`](REPORT.md), and the advice
they led to in [`MODELS.md`](../workbench/method/MODELS.md).

| Experiment | Where |
|---|---|
| Building, modelling and proposing the calculator's steps, by three model tiers | [`calculator-rounds.md`](calculator-rounds.md) |
| The same on a local model | [`local/`](local/README.md) |
| An interpreter instead of a compiler | [`interpreter/`](interpreter/README.md) |
| An agent designing a language alone | [`designer/`](designer/README.md) |
| rs-slight built again, led by a medium model and built by medium and small ones | [`rs-slight/`](rs-slight/README.md), ready to run |

This directory was `exp/` until 29 December 2026; older commits and tags
have it under that name.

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
