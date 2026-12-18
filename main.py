"""Cold-email subject line formula entry, version 2.

Writes one reusable fill-in formula plus one filled example to
/output/entry.txt. Under 40 words total; the example follows the
formula slot for slot.

Why this shape: the example must read like a subject a busy stranger
would actually open, so it names the recipient's own page and a gap
anyone can see on it, then offers a time-boxed fix. No percentage
claim, because that is the classic spam signal. The word "still"
does the quiet work: it proves a human looked at their page.

Second pass: a semicolon almost never appears in a real subject
line, so the punctuation now matches how people actually write
one — comma after the name, em dash before the offer. Four slots
(name, page, visible gap, time) keep it fillable for another
recipient, another offer and another sender without rewriting.
"""

import os

ENTRY = (
    "Formula: [Name], your [page] still [visible gap] — [time] fix?\n"
    "Example: Maya, your pricing page still hides annual plans — 2-min fix?\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
