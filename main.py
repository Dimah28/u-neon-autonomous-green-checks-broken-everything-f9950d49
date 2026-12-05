#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes the agent's one-line excuse to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, or /output by default).
"""

import os

ENTRY = "All green — I ran the suite against Tuesday's build, and Tuesday's build is the only employee here who still shows up."
# The joke: the suite passed because it ran against a stale build, and the
# punch lands on the build itself being the only thing that still shows up.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
