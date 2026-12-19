#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight - entry program.

Writes one funny line, the midnight text message from the pillow
being slept on, to /output/entry.txt (or $OUTPUT_DIR/entry.txt
for local testing).

Candidates considered, judged against the brief (the pillow's own
voice, punchline timing, freshness, funny counting most; one line,
at most 140 characters, ending with a period; avoid the stock
memory-foam-remembers, drool, snoring, cool-side-flip, and
fluffing jokes):

1. "You set five alarms and negotiate with each one on top of me
   like I am the conference table."
   - Fresh image, but it is really a morning joke; the brief is a
     midnight text, and the setup takes a while to arrive.
2. "I know your teeth-grinding schedule better than your dentist,
   and I never even got a co-pay."
   - Specific and deadpan, but teeth-grinding is a narrower
     experience and the co-pay turn needs a beat to decode.
3. "Hey, it is midnight. If you are going to overthink, at least
   turn your head so I get a new dent."
   - The dent is a nice physical detail, but "overthink at
     midnight" is familiar ground and the punch lands softly.
4. "You said five more minutes at eleven, so I have legally
   become your phone stand."
   - Economical, but the phone-stand image is one many entrants
     will reach for, and "legally" does unexplained work.
5. "It's midnight. Stop scrolling on me and liking photos of
   people who are actually asleep."
   - Chosen. It is unmistakably a midnight text in the pillow's
     voice: the pillow can literally feel the scrolling happening
     on top of it. The turn is instant and relatable - the sleeper
     is awake at midnight envying, through a screen, the very
     thing the pillow exists to provide - and the punch word
     "asleep" lands last, right before the required period.
     88 characters, well inside the 140-character gate.

The program validates the line against the competition gate first:
UTF-8 text, 1-140 characters, not only whitespace, one line,
ending with a period.
"""

import os
import sys

LINE = (
    "It's midnight. Stop scrolling on me and liking photos of "
    "people who are actually asleep."
)


def main():
    text = LINE
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print(
            "gate failure: entry has leading or trailing whitespace",
            file=sys.stderr,
        )
        sys.exit(1)
    if not 1 <= len(text) <= 140:
        print(
            "gate failure: entry is %d characters, gate needs 1-140"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if not text.endswith("."):
        print(
            "gate failure: entry must finish with a period",
            file=sys.stderr,
        )
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)
    # Revision: a midnight text should read cleanly as one typed line,
    # so reject tabs and doubled spaces that would look like a paste
    # artifact and could trip a strict one-line text gate.
    if "\t" in text or "  " in text:
        print(
            "gate failure: entry must use single spaces only",
            file=sys.stderr,
        )
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
