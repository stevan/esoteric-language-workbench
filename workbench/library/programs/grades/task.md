# Mark some students

- kind: ordinary
- needs: standard input, splitting text, text to numbers, decimals, division, sums, largest and smallest, and and or, formatted output
- from: the second rs-slight, December 2026: it ran all its wanted programs and lacked `/`, `and`, `>=` and `sum`
- ran: python, perl 5.38, rs-slight 54ecf43
- fails: rs-slight-2 fbbff5e has no `!=`, `/`, `>=`, `and`, `max`, `min`, `round`, `str/pad-end`, `str/pad-start`, `sum`, `trunc`

Each line of standard input is a student's name, a colon, and their scores,
whole numbers from 0 to 100 with a space before each: `Ann: 71 85 90`.

Print a line for each: the name in 6 columns, the average with one decimal
place right-aligned in 6, the lowest and the highest score each
right-aligned in 4, a space, and a grade. An average of 90 or more is an A,
80 a B, 70 a C, 60 a D, and anything less an F. After an A, B, C or D comes
` pass`, unless a score is under 40, when it's ` fail`. After an F it's
always ` fail`. A student with no scores has `no scores` in place of
everything after the name's columns.

Then print `best: ` and who has the highest average, the first of them if
two are equal, and `3 of 5 passed`, counting everyone.

No average in the input falls halfway between two decimals, so it doesn't
matter which way those are rounded.
