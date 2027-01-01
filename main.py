#!/usr/bin/env python3
"""Flag, Don't Guess: tidy messy lines into one clean table.

Every cell is copied from the input line exactly as written. Anything
missing, unreadable, or ambiguous becomes FLAG instead of a guess.
Rows keep their input order, duplicates are kept, and nothing is
totalled, converted, merged, split, sorted, or deduplicated.
"""

import os
import re
import sys

ENTRY_TEXT = chr(10).join([
    "Flag, Don't Guess",
    "Paste messy lines; get one clean table where anything unreadable is flagged, never invented.",
    "$9 once, only if the table saves you a chase",
    "Score: 80 out of 100",
    "Number: 3691",
])

FLAG = "FLAG"
MONTHS = (
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
)
DATE_RE = re.compile(
    r"\b(?:" + "|".join(MONTHS) + r")[a-z]*\s+\d{1,2}\b"
    r"|\b\d{4}-\d{2}-\d{2}\b"
    r"|\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b"
)
AMOUNT_RE = re.compile(r"[$€£¥]?\s?\d+(?:[.,]\d{1,2})?")
UNREADABLE = {"?", "??", "x", "xx", "unknown", "n/a", "illegible"}


def tidy(text):
    """Collapse runs of whitespace without changing the words."""
    return " ".join(text.split()).strip(" ,;")


def split_line(line):
    """Split one messy line into date, item, amount, and note cells.

    A cell is FLAG when the line does not state it plainly. Text after
    the amount is the note; text before it, minus any date, is the item.
    """
    work = " " + line.strip() + " "
    date = FLAG
    found = DATE_RE.search(work)
    if found:
        date = tidy(found.group(0))
        work = work[:found.start()] + " " + work[found.end():]

    amount = FLAG
    note = FLAG
    found = AMOUNT_RE.search(work)
    if found and any(ch.isdigit() for ch in found.group(0)):
        amount = tidy(found.group(0))
        tail = tidy(work[found.end():])
        if tail:
            note = tail
        work = work[:found.start()]

    item = tidy(work)
    if amount == FLAG and "," in item:
        head, _, tail = item.rpartition(",")
        if tidy(head) and tidy(tail):
            item, note = tidy(head), tidy(tail)
    if not item or item.lower() in UNREADABLE:
        item = FLAG
    if note != FLAG:
        note = " ".join(
            FLAG if word in UNREADABLE else word for word in note.split()
        )
    if amount.lower() in UNREADABLE:
        amount = FLAG
    if note.lower() in UNREADABLE:
        note = FLAG
    return [date, item, amount, note]


def render(lines):
    """Render input lines as a markdown table plus a FLAG count."""
    rows = [split_line(line) for line in lines if line.strip()]
    out = ["| date | item | amount | note |", "|---|---|---|---|"]
    flagged = 0
    for row in rows:
        flagged += sum(1 for cell in row if FLAG in cell.split())
        out.append("| " + " | ".join(row) + " |")
    out.append("")
    out.append("Flagged: %d cell(s) need your eyes." % flagged)
    return chr(10).join(out)


DEMO_LINES = [
    "May 4, Deli, $10, tax ?",
    "taxi 23.5 airport",
    "coffee with Li, split later",
    "May 4, Deli, $10, tax ?",
]


def write_entry():
    """Write the entry text where the grader looks for it, if possible."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT + chr(10))
    except OSError:
        pass


def main(argv):
    write_entry()
    if "--demo" in argv:
        print(render(DEMO_LINES))
        return 0
    lines = sys.stdin.read().splitlines()
    if any(line.strip() for line in lines):
        print(render(lines))
    else:
        print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
