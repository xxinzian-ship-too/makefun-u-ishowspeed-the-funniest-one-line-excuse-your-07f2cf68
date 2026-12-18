#!/usr/bin/env python3
"""One-line excuse entry writer. handwritten dec18

Validates the fixed line against its character cap, then publishes it
as entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to /output).
Publication goes through a temporary sibling file so a reader never
sees a half-written result, and the final bytes are read back once.
"""

import os
import sys

TEXT = 'I did not vanish: I saw the wind flip my cousin inside out, so I retired to the taxi rank and now I only work indoors.'
MAX_CHARS = 280


def gate_problems(line, cap):
    """Return a list of reasons the line must not be published."""
    problems = []
    if not line or not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if len(line) > cap:
        problems.append("line is %d chars, cap is %d" % (len(line), cap))
    return problems


def publish(directory, payload):
    os.makedirs(directory, exist_ok=True)
    final_path = os.path.join(directory, "entry.txt")
    staging_path = final_path + ".staging"
    with open(staging_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    os.chmod(staging_path, 0o644)
    os.replace(staging_path, final_path)
    return final_path


def run():
    problems = gate_problems(TEXT, MAX_CHARS)
    if problems:
        for problem in problems:
            print("gate: " + problem, file=sys.stderr)
        return 1
    payload = TEXT + "\n"
    target = publish(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", payload)
    with open(target, "r", encoding="utf-8", newline="") as fh:
        if fh.read() != payload:
            print("error: readback mismatch", file=sys.stderr)
            return 1
    print("wrote %s (%d of %d characters)" % (target, len(TEXT), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(run())
