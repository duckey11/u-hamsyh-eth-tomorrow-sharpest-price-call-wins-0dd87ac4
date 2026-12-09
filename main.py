#!/usr/bin/env python3
"""Write the ETH Tomorrow price call entry to /output/entry.txt.

Deterministic, stdlib only, no network. Creates /output with mode 0755
only when it creates the directory itself (never chmods a pre-existing
/output, e.g. the grader's 0777 root-owned mount), writes to a temp file
inside /output, then atomically moves it to entry.txt with mode 0644.
"""

import os

ENTRY = (
    "ETH fades to $1,400 tomorrow as the rebound off the $1,328 low "
    "stalls under $1,466 resistance after a 32% slide in 30 days, "
    "sellers reloading into thin books. Invalidated if ETH trades "
    "above $1,470."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
TMP_FILE = os.path.join(OUTPUT_DIR, ".entry.txt.tmp")


def main():
    try:
        os.mkdir(OUTPUT_DIR)
        os.chmod(OUTPUT_DIR, 0o755)
    except FileExistsError:
        pass
    with open(TMP_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(TMP_FILE, 0o644)
    os.replace(TMP_FILE, OUTPUT_FILE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
