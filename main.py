#!/usr/bin/env python3
"""Five Seconds to Explain the Glass -- make.fun entry.

The job: one sentence a house cat would say in the five seconds after
sweeping a glass off the table. The cat's defence here is a gossip
problem, not an accident: the glass kept telling the plants about the
cat's 3 a.m. zoomies, so the cat shut it up. No apology, no confession,
no gravity, no sunbeam -- just a cat protecting its reputation.

The program writes that one fixed sentence to /output/entry.txt. The
text never changes between runs: it is a constant in this file, and
before anything is written the program checks the constant against its
pinned SHA-256, character count and byte count, then reads the file
back and refuses to finish unless the bytes on disk match exactly.

Pure Python 3 standard library. No network, no input files, no secrets,
no randomness, no clock.
"""

import hashlib
import os
import sys

LINE = "It kept telling the plants about my 3 a.m. zoomies, so I shut it up."

# Pinned identity of the sentence, fixed when the entry was written:
# 68 characters, 68 bytes, all ASCII, one sentence.
EXPECTED_SHA256 = "58293d01d35e205a9458bd656a592512a885b5c23aebe9a1811f99a25818ca1c"
EXPECTED_CHARS = 68
EXPECTED_BYTES = 68

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_line(text):
    if not (1 <= len(text) <= 200):
        fail(f"line is {len(text)} characters, gate needs 1-200")
    if not text.strip():
        fail("line is only whitespace")
    if text.count("!") or text.count("?"):
        fail("line must be one sentence, no exclamation or question marks")
    # The line contains the abbreviation "a.m." (two dots that end no
    # sentence). Set it aside, then exactly one period may remain: the
    # final full stop.
    deabbrev = text.replace("a.m.", "am")
    if deabbrev.count(".") != 1 or not text.endswith("."):
        fail("line must be exactly one sentence ending in a period")
    encoded = text.encode("utf-8")
    if len(encoded) != EXPECTED_BYTES:
        fail(f"line is {len(encoded)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(encoded).hexdigest()
    if digest != EXPECTED_SHA256:
        fail(f"line sha256 {digest} does not match pinned {EXPECTED_SHA256}")
    return encoded


def main():
    encoded = check_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(encoded)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != encoded:
        fail("read-back differs from the pinned line")
    print(f"wrote {OUTPUT_PATH}: {len(LINE)} chars, {len(encoded)} bytes")
    print(f"sha256: {hashlib.sha256(written).hexdigest()}")


if __name__ == "__main__":
    main()
