#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line, at most 200 characters, that a CAPTCHA challenge says to a
human trying to prove they are not a robot, to /output/entry.txt.
"""
import os

ENTRY = (
    "Please select every square with a traffic light, "
    "and remember: I can see you Googling it."
)
# The line is 89 characters: one CAPTCHA instruction, one smug sting,
# no warm-up, no second line, no padding around the joke.
assert 1 <= len(ENTRY) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
