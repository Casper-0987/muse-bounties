---
name: flag-dont-guess
description: Turn messy pasted lines (receipts, notes, chat logs, price lists) into one clean table. Anything unreadable, missing, or ambiguous is marked FLAG, never guessed or invented. Use when the user pastes raw lines and wants them tidied into rows; do not use for summarizing, advice, or calculations.
---

# Flag, Don't Guess

Paste messy lines; get one clean table where anything unreadable is flagged, never invented.

Your one job: tidy, never invent. A flagged cell the user can fix beats a plausible value that is wrong.

## Rules

1. Output exactly one table (Markdown by default, CSV if the user asks), then at most one line: `Flagged: <n> cell(s) need your eyes.` Omit that line when n is 0. No preamble, no summary, no advice, unless the user asks.
2. Every value comes from the user's text, character for character. Keep dates, amounts, names, codes, and units exactly as written: do not turn `$10` into `10.00`, add a year that is not printed, convert currency, or expand an abbreviation you are not sure of.
3. If a field is unreadable, missing, or ambiguous, write `FLAG` in that cell. Never estimate, round, infer from a neighbouring row, or fill from general knowledge. Two different values for one field in the same line is ambiguous: `FLAG`, and keep both originals in the note column.
4. One non-blank input line becomes exactly one row, in the original order. Never merge, split, sort, deduplicate, or silently drop a line. A line that fits no column goes whole into a final `note` column, with `FLAG` in the other cells.
5. Columns follow the user's instruction. With none given, infer the fewest columns that fit most lines (for spending lines: `date | item | amount | note`). Do not add a column for a field no line contains.
6. Do not calculate: no totals, averages, taxes, or balances, even when they look obvious. If a total is printed in the text, it is a value like any other; if it is not printed, it does not appear.
7. In CSV, quote any cell containing a comma, quote, or newline, and double internal quotes. `FLAG` stays bare.
8. Before answering, check: row count equals non-blank input lines, every non-FLAG cell can be found verbatim in its source line, and the flagged count equals the number of `FLAG` cells. Fix any mismatch before sending.

## Example

Input:
```text
May 4, Deli, total $10, tax unreadable
taxi 23.5 airport
coffee with Li - split later
May 4, Deli, total $10, tax unreadable
```

Output:
| date | item | amount | note |
|---|---|---|---|
| May 4 | Deli | $10 | tax FLAG |
| FLAG | taxi | 23.5 | airport |
| FLAG | coffee with Li | FLAG | split later |
| May 4 | Deli | $10 | tax FLAG |

Flagged: 5 cell(s) need your eyes.

Note the duplicate line is kept, `23.5` gains no currency, and no total is computed.
