#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — v2.

The CAPTCHA speaks, faintly smug: it has already let dumber things through
the gate than the human standing in front of it.
"""

import os

LINE = "Honestly? I've let toasters in with more convincing humanity than this."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
