# Sum up some measurements

- kind: ordinary
- needs: standard input, text to numbers, telling a number from other text, decimals, division, square root, sorting numbers, picking the nth item, largest and smallest, formatted output
- from: the second rs-slight, December 2026: it ran all its wanted programs and lacked `/`, `nth`, `math/sqrt` and `num?`
- ran: python, perl 5.38, rs-slight 54ecf43
- fails: rs-slight-2 fbbff5e has no `!=`, `/`, `abs`, `and`, `member?`, `nth`, `or`, `pow`, `round`, `sqrt`, `str/ends-with`, `str/pad-end`, `str/pad-start`, `str/starts-with`, `sum`, `trunc`

Read lines from standard input. A line is a measurement if it's a number:
perhaps a `-`, then digits, then perhaps a dot and more digits. Spaces
around it don't count. Any other line is skipped, an empty one too.

Print `8 measurements, 4 lines skipped`. Then print these, each name in 10
columns and the number, with two decimal places, right-aligned in 8:

- `smallest` and `largest`
- `mean`
- `median`: the middle one when they're sorted, or the mean of the middle
  two when there's an even number of them
- `deviation`: the square root of the mean of the squares of each one's
  difference from the mean

None of the answers falls halfway between two decimals.
