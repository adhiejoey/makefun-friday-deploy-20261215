#!/usr/bin/env python3
"""One line of real Friday-deploy pain, with timestamps as evidence.

Writes one line to entry.txt in the make.fun output directory.
Standard library only, deterministic, no network. 110 characters,
inside the 140 gate.
"""
import os

# Measured proof up front: 4:58 deploy, 5:01 consequences. The typo
# getting a support group is the ambush twist; on-call is the bill.
SETUP = "I deployed Friday at 4:58 p.m. for a typo;"
PUNCH = "by 5:01 the typo had a support group and I was its weekend on-call."

ENTRY = SETUP + " " + PUNCH
MAX_CHARS = 140  # gate: one line, 1-140 characters


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output")


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS and "\n" not in ENTRY
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
