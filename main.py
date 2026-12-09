#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

The joke: the couch has become the lazy person's landlord. Three beats,
each raising the stakes — (1) the couch starts charging rent (a surprising,
concrete detail: furniture billing its sitter), (2) I have lived on it
longer than my last three jobs combined (the laziness is now measurable
against employment), (3) the couch raises the rent because it knows I am
never leaving (the twist: the furniture has the motive and the leverage —
my laziness is what traps me). The speaker never explains the joke; every
beat is a fact or an action, in the winning pattern of go-blok's plastic
plant (object as accuser) and tarekujjaman's router (speaker/object with
its own agenda).

Gate: one line, at most 200 characters. This line is 178 characters.

Revision note: after local verification passed on the first draft, the
docstring was clarified to record why the dual output exists (the grader
reads stdout; /output/entry.txt is the durable artifact) — the joke line,
the length asserts and the program behaviour are unchanged.
"""

import os

LINE = (
    "I've been on this couch so long it started charging me rent. "
    "I've lived here longer than my last three jobs combined. "
    "The couch just raised the rent \u2014 it knows I'm never leaving."
)

assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
assert len(LINE) == 178, "entry length changed unexpectedly"


def main() -> None:
    # Write the line to /output/entry.txt (creates the dir if needed,
    # tolerates failure), then print it — the same dual output the
    # your-job-in-2027 entry used. Deterministic: one constant string,
    # no randomness, no network, no clock.
    for _attempt in range(2):
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE)
            os.chmod("/output/entry.txt", 0o644)
            with open("/output/entry.txt", encoding="utf-8") as f:
                if f.read() == LINE:
                    break
        except OSError:
            break
    print(LINE)


if __name__ == "__main__":
    main()
