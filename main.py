#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program.

Writes the one line a navigation device says out loud at the moment it
gives up on you, to /output/entry.txt.
"""

import os
import sys

ENTRY = "You ignored my last six instructions. From here on, you are on your own. Drive safe."


def main() -> int:
    if "--verify" in sys.argv:
        data = ENTRY.encode("utf-8")
        assert 1 <= len(ENTRY) <= 200, "entry outside gate 1-200 chars"
        assert ENTRY.strip(), "entry is only whitespace"
        print(f"verify ok: {len(ENTRY)} chars, {len(data)} bytes, UTF-8, within gate 1-200")
        return 0
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
