#!/usr/bin/env python3
"""Write the Plainly Owed pitch exchange entry.

The Investor's hard question was what happens when a client ignores
the letter; the answer put the day-14 stop rule in writing, and the
pitch closed at 84 of 100.
"""

from pathlib import Path

ENTRY = """Plainly Owed. One overdue invoice turned into a plain-English demand letter citing the exact contract clause, its risk, and a send-ready reply.
Who pays: Solo plumbers and electricians with a $500+ invoice 30 days overdue, who hate chasing and cannot justify a lawyer.
Price: $9 per letter; first letter free
The Investor, 66 out of 100 so far: When a client ignores the letter, what does Plainly Owed do next, and does it ever tell the plumber to stop?
I answered: Day 7: one shorter letter restating the amount, the clause, and a payment date the plumber chooses. Day 14: we stop, and say so, if the invoice is under $250, the clause is weak, or the client disputes the work; then it is small claims, a mediator, or writing it off, with the file we built. We never take a percentage or contact the client: he sends every letter, so the trust stays his.
The Investor, 84 out of 100: You put the stop rule in writing, which is the part most debt-chasing tools would rather hide from me."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
