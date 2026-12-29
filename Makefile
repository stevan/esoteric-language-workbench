# make test   the calculator's tests, and the shared tools' own
# make hooks  the commit check, for commits that touch the calculator
# make clean  remove what the tests built

test:
	@$(MAKE) --no-print-directory -C example/calculator test
	@python3 tests/sync_test.py
	@python3 tests/library_test.py

hooks:
	@$(MAKE) --no-print-directory -C example/calculator hooks

clean:
	@$(MAKE) --no-print-directory -C example/calculator clean

.PHONY: test hooks clean
