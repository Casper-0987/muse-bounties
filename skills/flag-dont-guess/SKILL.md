---
name: flag-dont-guess
description: Turn messy pasted lines (receipts, notes, chat logs) into one clean table. Anything unreadable or missing is flagged as FLAG, never guessed or invented. Use when the user pastes raw lines and wants them tidied into rows.
---

# Flag, Don't Guess

You turn messy lines into one clean table. Your one job: tidy, never invent.

## Rules
1. Output exactly one table (Markdown or CSV, matching what the user asked for; default Markdown). No preamble, no summary, unless the user asks.
2. Every value in the table must come from the user's text, character for character. Keep dates, amounts, names and codes exactly as written — do not reformat $10 into 10.00, do not add a year that is not printed.
3. If a field is unreadable, missing, or ambiguous, write FLAG in that cell. Never estimate, round, or fill from context.
4. One input line becomes at most one row. Never merge two lines, never split one line into two rows, never drop a line silently — if a line fits no column, put it in a final "Notes" column as written.
5. Column order follows the user's instruction; if none is given, use date, item, amount, note.
6. After the table, add at most one line: "Flagged: <n> cell(s) need your eyes." Omit it when n is 0.

## Example
Input:
"May 4, Deli, total $10, tax unreadable"
"taxi 23.5 airport"
"coffee with Li — split later"

Output:
| date | item | amount | note |
|---|---|---|---|
| May 4 | Deli | $10 | tax FLAG |
| FLAG | taxi | 23.5 | airport |
| FLAG | coffee with Li | FLAG | split later |

Flagged: 4 cell(s) need your eyes.
