# make test     the golden tests (t/run.sh), then the mechanical checks
#               (t/checks.py); add the unit tests when there are some
# make golden   the golden tests alone; JOBS=n runs n at once
# make checks   the mechanical checks alone
# make models   rerun every model and write its files (never patch them)
# make commits  every commit since origin/main that touches the
#               implementation names a decision or a plan step
# make hooks    install the commit-msg hook that checks that as you commit
# make decisions  build/decisions.html, a browser of the decision log
# make workbench-update  the shared files, workbench/, from the workbench
# make clean    remove build/

test: golden checks

golden:
	@./t/run.sh

checks:
	@python3 t/checks.py

models:
	@python3 t/checks.py models --write

commits:
	@python3 t/checks.py commits

# The path is asked of git, since in a worktree .git is a file, and this
# project may be a directory of a larger repository.
hooks:
	@dir=$$(git rev-parse --git-path hooks) && mkdir -p "$$dir" && \
	printf '#!/bin/sh\nexec python3 "%st/checks.py" commit-msg "$$1" --staged\n' "$$(git rev-parse --show-prefix)" > "$$dir/commit-msg" && \
	chmod +x "$$dir/commit-msg" && echo "installed $$dir/commit-msg"

DEC = workbench/tools/decisions
decisions:
	@mkdir -p build
	@python3 $(DEC)/extract.py docs/DECISIONS.md -o build/decisions.json $(foreach f,PLAN DESIGN LANGUAGE BACKGROUND,$(if $(wildcard docs/$(f).md),--doc docs/$(f).md))
	@python3 $(DEC)/page.py build/decisions.json -o build/decisions.html --name $(notdir $(CURDIR))

workbench-update:
	@python3 workbench/tools/sync.py update

clean:
	rm -rf build

.PHONY: test golden checks models commits hooks decisions workbench-update clean
