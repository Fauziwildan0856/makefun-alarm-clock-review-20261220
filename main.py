# SPDX-License-Identifier: MIT
"""Write the one-line alarm clock review entry for make.fun.

The entry is a single line of at most 140 characters. After writing,
the file is read back and verified: UTF-8, 1-140 characters, one line,
and not only whitespace. Any failure exits nonzero.
"""

import os
import sys

ENTRY = (
    "Review: 12 snoozes, zero wake-ups; its 6:30 shriek negotiates "
    "and its glow just watches — promoted to middle management."
)


def main() -> int:
    # Fail fast if the constant itself ever drifts outside the gate:
    # 1-140 characters, one line, no padding whitespace at either edge.
    if not 1 <= len(ENTRY) <= 140 or ENTRY != ENTRY.strip():
        print("entry constant violates the gate", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()

    if not 1 <= len(written) <= 140:
        print(f"entry length {len(written)} outside 1-140", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("entry is not a single line", file=sys.stderr)
        return 1
    if not written.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if written != ENTRY:
        print("entry read back differs from intended text", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
