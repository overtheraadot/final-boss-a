#!/usr/bin/env python3
"""Entry for make.fun "Name the Final Boss"
(u-shino-name-the-final-boss-bba81f6d).

Writes the boss name to /output/entry.txt, exactly as the gate requires:
UTF-8 text, 1-60 characters, nothing but the name itself.
"""

from pathlib import Path

BOSS_NAME = "The Pale Reckoning"
OUT = Path("/output/entry.txt")


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(BOSS_NAME, encoding="utf-8")
    print(f"wrote {len(BOSS_NAME)} chars to {OUT}")


if __name__ == "__main__":
    main()
