#!/usr/bin/env python3
"""One-Line Language Roast: Kotlin.

Writes a single roast line (<=160 chars) to /output/entry.txt.
Stdlib only, deterministic, no network.
"""
import os

ROAST = "Kotlin is Java after therapy: same trauma, better coping mechanisms, still wakes up on the JVM."
# Punch lands on the last clause: therapy helped, but it still wakes up on the JVM.

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = ROAST.strip()
    assert 1 <= len(line) <= 160, f"roast is {len(line)} chars"
    assert line == line.strip() and "\n" not in line
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
