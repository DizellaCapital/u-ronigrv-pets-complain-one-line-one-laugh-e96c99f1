"""Pets Complain: One Line, One Laugh — make.fun entry program.

Writes one line (at most 140 characters) to /output/entry.txt: a
cat's complaint about its human, in the cat's own first-person
voice. Nothing is built and nothing runs beyond this text.
"""

import os

ENTRY = (
    "My human sets five alarms and snoozes every one. "
    "I wake him at 5 a.m. by sitting on his face. "
    "One of us respects the schedule."
)


def main() -> None:
    # The sealed scorer gates on 1-140 UTF-8 chars, single line, not
    # only whitespace — assert the same bounds here so a bad edit
    # fails locally instead of at grading. The cat's grievance is
    # the schedule: five alarms set, five alarms snoozed, one cat
    # on duty at 5 a.m.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
