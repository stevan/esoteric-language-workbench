# Print a month's calendar

- kind: ordinary
- needs: standard input, splitting text, text to numbers, whole division and remainder, and and or, picking the nth item, formatted output
- from: Unix's `cal`; the second rs-slight, December 2026: it ran all its wanted programs and lacked `and`, `or`, `/` and `nth`
- ran: python, perl 5.38, rs-slight 54ecf43
- fails: rs-slight-2 fbbff5e has no `and`, `nth`, `or`

Each line of standard input is a month and a year: `2 2028`. Print the
month's name and the year, the line `Mo Tu We Th Fr Sa Su`, then a line for
each week, each day right-aligned in 2 columns with a space between them,
and then an empty line. A line has no spaces after its last day.

For a month that isn't from 1 to 12, print `no month 13` and an empty line.
No year is before 1900.

Work it out, and don't ask a library. 1 January 1900 was a Monday. A year is
a leap year if it divides by 4 and not by 100, or if it divides by 400.
