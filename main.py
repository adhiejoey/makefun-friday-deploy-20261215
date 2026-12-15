#!/usr/bin/env python3
"""Friday deploy pain in two timestamps.

Stdlib only, deterministic, writes entry.txt to MAKEFUN_OUTPUT_DIR.
"""
import os

LINE = (
    "I deployed Friday at 4:58 p.m. for a typo; "
    "by 5:01 the typo had a support group and I was its weekend on-call."
)
LIMIT = 140  # gate one line 1-140; 4:58 deploy, 5:01 on-call


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    emit(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
