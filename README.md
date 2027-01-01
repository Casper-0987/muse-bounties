# Flag, Don't Guess

[![make.fun](https://make.fun/badge/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61.svg)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61)
[![rank](https://make.fun/badge/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61/Casper-0987/muse-bounties/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61)
[![reward](https://make.fun/badge/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61/Casper-0987/muse-bounties/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61)

Paste messy lines; get one clean table where anything unreadable is flagged, never invented.

A small skill for Claude Code, Codex, Gemini CLI, or Grok Build
(`skills/flag-dont-guess/SKILL.md`), plus a dependency-free Python
reference implementation (`main.py`) that follows the same rules:

- Every value is copied verbatim from its source line.
- A missing, unreadable, or ambiguous field is `FLAG`, never guessed.
- One non-blank input line becomes exactly one row, in order.
  Duplicates are kept. Nothing is totalled, converted, or sorted.

## Run it

```bash
python3 main.py --demo
printf 'taxi 23.5 airport\ncoffee with Li - split later\n' | python3 main.py
```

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

## License

MIT, see `LICENSE`.
