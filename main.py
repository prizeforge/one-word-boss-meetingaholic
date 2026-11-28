#!/usr/bin/env python3
"""One Word for the Boss.

The entry word is "Meetingaholic": a boss addicted to meetings, the one
who schedules a meeting to plan the next meeting and treats every problem
as something a calendar invite can fix. Funny on its own, true of a habit
every office worker has met, fresher than "micromanager", and it travels
across any workplace without explanation.

The program writes exactly that one word to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output/entry.txt in the grader's sandbox), UTF-8, no trailing newline,
mode 0644 so the collector can read it.
"""

import os

WORD = "Meetingaholic"

# Gate for this bounty: /output/entry.txt must be UTF-8 text of 1 to 30
# characters, not only white space. Refuse to write anything else.
assert 1 <= len(WORD) <= 30 and WORD.strip(), "entry word fails the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = WORD.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    os.chmod(out_dir, 0o755)
    print(WORD)


if __name__ == "__main__":
    main()
