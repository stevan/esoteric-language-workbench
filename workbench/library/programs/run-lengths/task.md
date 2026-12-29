# Pack repeated letters, and unpack them

- kind: ordinary
- needs: standard input, single characters, repeating text, building text, text to numbers, telling a number from other text, and and or
- from: the second rs-slight, December 2026: it ran all its wanted programs and lacked `and`, `or` and `>=`
- ran: python, perl 5.38, rs-slight 54ecf43
- fails: rs-slight-2 fbbff5e has no `!=`, `and`, `member?`, `or`, `str/repeat`, `str/starts-with`

Each line of standard input is `pack ` or `unpack `, and then a text of at
least one character.

Packing replaces each run of the same character with how long it is and the
character, so `aaab` becomes `3a1b`. A run can be longer than nine. A text to
be packed has no digits in it.

Unpacking goes back. A packed text is one or more of these: a whole number
over 0 that doesn't begin with a 0, and then a character that isn't a digit.
Anything else is `not packed`.

Print the line, ` -> `, and the result.
