#!/usr/bin/env python3
"""Two-hours-late text, alarm-disagreement appeal angle. Stdlib only; writes /output/entry.txt."""
import os

TEXT = 'My alarm and I had a disagreement; it won, I slept through the appeal. On my way now.'


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
