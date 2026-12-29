# The calculator's design

The design as agreed. [`DECISIONS.md`](DECISIONS.md) has the reasons and
what was turned down, and [`LANGUAGE.md`](LANGUAGE.md) has the language in
full.

- **What it's for** (D1): exercising the process, with steps, models and
  checks. It grows only as far as that needs.
- **The language**: integers of 63 bits (D4) and booleans (D11);
  seventeen operators on two operands each (D3, D5, D12, D15 to D19); `if`
  (D13); and `within`, a budget of operations (D20 to D24). Evaluation is
  left to right (D25), and a fault ends the program (D6).
- **Values** (D4, D14): one 64-bit word, its low bit 0 for an integer and
  its low two bits `11` for a boolean. Nothing is allocated.
- **The compiler** (D2, D7, D26): TypeScript, run by Node as it is, that
  emits one C expression. Its errors come before the program runs, with a
  position.
- **The runtime** (D6, D27): C, a function per operator, each charging the
  budget, then checking its operands, then computing.

## Open questions

- Which fault is reported when one operator could fault two ways. The
  runtime checks types first.
- Nesting: clang refuses the C of a program some 250 levels deep, and the
  reader runs out of Node's stack by 20,000.
