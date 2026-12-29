# workbench/

The files every project shares, from
[esoteric-language-workbench](https://github.com/stevan/esoteric-language-workbench).

**In a project, don't edit them here.** `make checks` fails if one
changed. Something only your project needs goes in a file of your own, and
a check goes in `t/checks.py`. Something every project would want is
changed in the workbench, and then every project can have it:

```bash
make workbench-update
```

| | |
|---|---|
| `method/PROCESS.md` | How the work is done, and why |
| `method/golden-tests.md` | Where expected output comes from, and what keeps a test the same every time |
| `method/test-models.md` | Small programs that work out what a test should print |
| `method/MODELS.md` | Which size of AI model for which task |
| `tools/checks.py` | The checks every project runs, called by its own `t/checks.py` |
| `tools/decisions/` | A browser for a decision log, the documents beside it, and where each step stands |
| `tools/index.py` | An index of the documents, for when they're too long to read |
| `tools/sync.py` | Installs, updates and guards this folder |
| `MANIFEST` | In a project: which version this is, and what each file should be |

These files are under the MIT License, in `LICENSE` beside this file,
whatever licence the project has.
