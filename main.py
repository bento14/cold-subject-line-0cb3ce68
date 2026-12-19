"""Cold-email subject line formula entry, version 3.

Writes one reusable fill-in formula plus one filled example to
/output/entry.txt. Under 40 words total; the example follows the
formula slot for slot.

Why this shape: version 2 asked the sender to audit a stranger's
page and promise a two-minute fix, which most senders cannot
actually deliver. Version 3 starts from a trigger anyone can see
today on a careers page, then offers a peer's named asset with a
time cost attached. The ask is sendable, the research is visible,
and there is no percentage claim to trip a spam filter.

Second pass: six slots (name, trigger, company, peer, time, fix)
were checked against the example one by one — Maya, 14 open SDR
roles, Acme, Bolt, 9-min, ramp checklist — so a sender in another
vertical swaps values without rewriting the sentence. The question
mark carries the call to action; no extra verb is needed.
"""

import os

ENTRY = (
    "Formula: [Name], noticed [trigger] at [company] — want [peer]'s [time]-min [fix]?\n"
    "Example: Maya, noticed 14 open SDR roles at Acme — want Bolt's 9-min ramp checklist?\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
