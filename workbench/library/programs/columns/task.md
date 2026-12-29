# Line up a table's columns

- kind: ordinary
- needs: standard input, splitting text, telling a number from other text, nested lists, picking the nth item, largest and smallest, every and any, padding text
- from: Unix's `column`; the second rs-slight, December 2026: it ran all its wanted programs and lacked `nth`, `max`, `str/pad-end` and `str/pad-start`
- ran: python, perl 5.38, rs-slight 54ecf43
- fails: rs-slight-2 fbbff5e has no `and`, `max`, `member?`, `nth`, `or`, `str/ends-with`, `str/pad-end`, `str/pad-start`, `str/repeat`, `str/starts-with`

Read lines of cells separated by commas. No cell has a comma in it. The
first line is the headings, and no line has more cells than it. One with
fewer has empty cells for the rest.

Print the table with each column as wide as its widest cell, heading
included, and two spaces between columns. Under the headings goes a line of
`-`, as many as each column is wide.

A column is right-aligned, heading and all, if every cell under its heading
is empty or a whole number, perhaps negative. Any other is left-aligned. No
line ends in a space.
