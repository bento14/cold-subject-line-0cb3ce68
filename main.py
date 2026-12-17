"""Cold-email subject line formula entry.

Writes one reusable fill-in formula plus one filled example to
/output/entry.txt. Under 40 words total; the example follows the
formula slot for slot.

Second-pass edit notes: the trigger comes before the peer proof so
the reader sees their own situation first, then evidence it can be
fixed; the quantified result and timeframe keep the claim concrete
instead of praise, and five obvious slots keep it reusable for any
recipient, offer, or sender without rewriting the shape.
"""

import os

ENTRY = (
    "Formula: [Name] — saw [trigger]; [peer] cut [pain] [x]% in [time]\n"
    "Example: Maya — saw 12 new reps; Bolt cut ramp time 31% in 60 days\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
