# make test     the compiler's unit tests, the golden tests (t/run.sh), and
#               the mechanical checks (t/checks.py: every model's files are
#               what it writes now; every test has its .expected; every
#               referee in t/referee/ agrees with every test it covers)
# make unit     the unit tests alone (node:test)
# make golden   the golden tests alone; JOBS=n runs n at once
# make checks   the mechanical checks alone
# make models   rerun every model and write its files (never patch them)
# make commits  every commit since origin/main that touches the
#               implementation names a decision or a plan step
# make hooks    install the commit-msg hook that checks that as you commit
# make sanitize the golden tests built with clang's UBSan and ASan, every
#               finding fatal; not part of make test, since it needs
#               clang's sanitizer runtime (Xcode has it; on Ubuntu,
#               apt-get install libclang-rt-18-dev). Run it after any
#               change to the runtime
# make check    type-check the compiler (needs `npm install` first)
# make decisions  build/decisions.html, a browser of the decision log
# make index    docs/INDEX.md, a line per decision and step, for when the
#               documents are too long to read
# make clean    remove build/
#
# Step 0 compiles to C and links with cc, so a binary runs on the machine
# that built it and nothing is cross-compiled. When a native target comes,
# TARGETS and a cross-compiler plus emulator go here, as a64-slight's
# Makefile has them.

test: unit golden checks

# The golden tests under another C compiler, since the cloud machine's cc
# is gcc and a Mac's is clang: LANG_CC=clang make golden, or this.
golden-clang:
	@LANG_CC=clang ./t/run.sh

sanitize:
	@LANG_CC="clang -fsanitize=undefined,address -fno-sanitize-recover=all" ./t/run.sh

unit:
	node --test "compiler/tests/**/*.test.ts"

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

check:
	npx tsc --noEmit

DEC = workbench/tools/decisions
# The project's other documents, those worth reading beside the log first.
DOCS = $(filter-out docs/DECISIONS.md docs/INDEX.md,$(wildcard docs/LANGUAGE.md docs/DESIGN.md docs/PLAN.md) $(filter-out docs/LANGUAGE.md docs/DESIGN.md docs/PLAN.md,$(wildcard docs/*.md)))
decisions:
	@mkdir -p build
	@python3 $(DEC)/extract.py docs/DECISIONS.md -o build/decisions.json $(foreach f,$(DOCS),--doc $(f))
	@python3 $(DEC)/page.py build/decisions.json -o build/decisions.html --name $(notdir $(CURDIR))

index:
	@python3 workbench/tools/index.py

clean:
	rm -rf build

.PHONY: test unit golden golden-clang sanitize checks models commits hooks check decisions index clean
