#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - make.fun entry.

Writes a single sentence (203 characters) to /output/entry.txt.
No network, no dependencies, standard library only.
"""
import os
import sys

SENTENCE = (
    "Give every daily check-in a streak badge that levels up and unlocks "
    "a limited mint only after 7 consecutive check-ins, so missing a day "
    "costs the streak and coming back daily earns a badge worth minting."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    # When run locally for testing, /output may not be writable; fall back to ./output
    try:
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except (OSError, PermissionError):
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
