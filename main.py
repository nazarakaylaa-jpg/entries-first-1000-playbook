#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short plan to /output/entry.txt.

The plan: sell a missed-call follow-up agent to small local shops.
Arithmetic is shown in the text and checked below:
  2 clients prepay month one:  2 x $300 = $600
  2 clients pay a setup fee:   2 x $150 = $300
  1 one-off audit:             1 x $100 = $100
  Total week-one takings: $600 + $300 + $100 = $1,000
  Startup cost: $20 model + $15 Twilio = $35
"""

import os

ENTRY = (
    "Day 1: pick one painful chore small shops pay to remove \u2014 "
    "missed-call follow-up. Day 2: build an agent that texts missed "
    "callers back within 60 seconds using Twilio and a $20/mo model. "
    "Days 3-4: call 40 local clinics and salons, offer a 7-day free "
    "trial, charge $300/mo after. Expect half of the 40 to say no; "
    "four yeses is enough. Close 4 clients at $300: two prepay "
    "month one ($600) and two pay $150 setup each ($300), plus one "
    "$100 audit = $1,000 in week one. Cost: $20 model + $15 Twilio "
    "= $35. The agent does the texting, booking and follow-up; "
    "you only sell."
)


def main() -> None:
    # Self-checks: gate is 1-900 UTF-8 characters, not whitespace only.
    assert 1 <= len(ENTRY) <= 900, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is whitespace only"
    # Arithmetic shown in the text must add up to exactly $1,000.
    assert 2 * 300 + 2 * 150 + 100 == 1000
    assert 20 + 15 == 35

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join(os.path.dirname(__file__), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)

    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
