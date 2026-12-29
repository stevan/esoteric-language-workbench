# Keep a to-do list in a file

- kind: ordinary
- needs: standard input, reading files, writing files, splitting text, text to numbers, picking the nth item, removing the nth item, and and or
- from: the second rs-slight, December 2026: it ran all its wanted programs and lacked `io/slurp`, `io/spew`, `nth` and `and`
- ran: python, perl 5.38, rs-slight 54ecf43
- fails: rs-slight-2 fbbff5e has no `!=`, `>=`, `and`, `io/slurp`, `io/spew`, `nth`, `str/starts-with`

The list is in `to-do.txt` in the current directory, one thing to a line.
The file doesn't exist when the program starts.

Each line of standard input is a command. The program reads the file again
for each one and writes it after each change, and remembers nothing in
between.

- `add buy milk` puts it at the end, and prints `added 1: buy milk`, with
  its number in the list.
- `done 2` removes the second, and prints `done: call Bob`.
- `first 3` moves the third to the top, and prints `first: pay rent`.
- `list` prints each with its number, `1. buy milk`, or `nothing to do`.

The number is always a whole number. When there's nothing with it, print
`there is no 7`. Any other line prints `what is `, the line, and `?`.
