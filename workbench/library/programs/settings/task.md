# Read some settings, with defaults

- kind: ordinary
- needs: standard input, trimming text, splitting text, searching text, maps, telling a number from other text, whether an item is in a list, and and or
- from: every program with a settings file; the second rs-slight, December 2026: it ran all its wanted programs and lacked `and`, `or` and `member?`
- ran: python, perl 5.38, rs-slight 54ecf43
- fails: rs-slight-2 fbbff5e has no `!=`, `and`, `member?`, `or`, `str/ends-with`, `str/starts-with`

Read settings from standard input as far as the line `---`. Spaces at the
ends of a line don't count.

- `[server]` begins a section.
- `port = 8080` is a setting in the section it's under. The name is before
  the first `=`, and spaces around either side don't count. The value may be
  empty. A second one of the same name replaces the first.
- An empty line, or one that begins with `#`, is nothing.
- Anything else prints `line 9: not understood`, and so does a setting with
  no name, or before any section.

After `---` each line is a question: `server.port`, or `server.port or 80` to
say what to use when there's no such setting. Print the setting's name, and:

- ` is on` for a value of `on`, `yes` or `true`, and ` is off` for `off`,
  `no` or `false`
- ` is the number 8080`, if it's all digits
- ` is "my box"` for any other
- ` is not set`, with no setting and no default
