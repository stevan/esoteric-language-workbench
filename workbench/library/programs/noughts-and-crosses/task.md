# Referee some games of noughts and crosses

- kind: ordinary
- needs: standard input, splitting text, text to numbers, picking the nth item, changing the nth item, whether an item is in a list, every and any, and and or
- from: the second rs-slight, December 2026: it ran all its wanted programs and lacked `nth`, `and`, `or` and `member?`
- ran: python, perl 5.38, rs-slight 54ecf43
- fails: rs-slight-2 fbbff5e has no `!=`, `and`, `member?`, `nth`, `or`

Each line of standard input is a game: the squares played, in order, X
first and then in turn. The squares are numbered from 1 to 9, along the top
row, then the middle, then the bottom.

Print the board as it ended, a line for each row, with `X`, `O`, or `.` for
an empty square. Then print one of these, and an empty line:

- `X wins` or `O wins`, with three in a row, a column or a diagonal
- `a draw`, when every square is taken and nobody has won
- `not finished`
- `move 4: 5 is taken`, `move 2: 12 is not a square` or `move 6: the game is
  over`, for the first move that can't be made. The game stops there. When
  more than one applies, `the game is over` comes before the others.
