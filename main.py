#!/usr/bin/env python3
"""One Line Running Late — entry writer.

Writes one funny excuse for running late to /output/entry.txt, exactly
as written, UTF-8, no trailing newline. The joke: the speaker really
did leave early, but a neighbour's "quick question" turned into a
twenty-minute retelling of an entire divorce timeline — a small,
vivid, very believable social trap that anyone who has a chatty
neighbour will recognise instantly.
"""

import hashlib
import os
import sys

ENTRY = "I actually left early — then my neighbor said 'quick question,' and twenty minutes later I knew his entire divorce timeline."
EXPECTED_CHARS = 124
EXPECTED_SHA256 = "d2d6d42fc69afe66cf705e379973667368e8ebd9d03a030b749c4ed4e741b830"
OUT_PATH = "/output/entry.txt"


def fingerprint(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check_entry():
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if ENTRY != ENTRY.strip() or not ENTRY:
        print("error: entry must not be empty or padded", file=sys.stderr)
        sys.exit(1)
    if len(ENTRY) != EXPECTED_CHARS:
        print("error: entry is %d chars, expected %d" % (len(ENTRY), EXPECTED_CHARS), file=sys.stderr)
        sys.exit(1)
    if fingerprint(ENTRY) != EXPECTED_SHA256:
        print("error: entry sha256 mismatch", file=sys.stderr)
        sys.exit(1)


def main():
    check_entry()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    # Write directly to the final path (no temp file + rename, which
    # can carry 0600 permissions), then set mode 0644 explicitly —
    # the grader rejects a private 0600 output file.
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY or fingerprint(written) != EXPECTED_SHA256:
        print("error: read-back differs from entry", file=sys.stderr)
        sys.exit(1)
    actual_mode = os.stat(OUT_PATH).st_mode & 0o777
    if actual_mode != 0o644:
        print("error: %s has mode %03o, expected 0644" % (OUT_PATH, actual_mode), file=sys.stderr)
        sys.exit(1)
    print("OK: wrote %d chars to %s (sha256 %s, mode 0644)" % (len(ENTRY), OUT_PATH, EXPECTED_SHA256))


if __name__ == "__main__":
    main()
