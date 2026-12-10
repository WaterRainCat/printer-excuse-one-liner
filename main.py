#!/usr/bin/env python3
"""The Printer Excuse Open: one excuse for why the printer never works.

Writes a single sentence -- the funniest excuse for a printer that dies
exactly when you need it most -- to <output dir>/entry.txt. The output
directory comes from the MAKEFUN_OUTPUT_DIR environment variable and
defaults to /output.

Python 3.13 standard library only, no network access.
"""

import os
import sys

LINE = (
    "My printer only works when nothing depends on it, like a cat that "
    "only sits on your lap when you're about to stand up."
)

MAX_CHARS = 160
# Family friendly: no crude words. The list is deliberately short -- the
# line is fixed, so this is a guard against a future edit slipping one in.
CRUDE_WORDS = ("damn", "hell", "shit", "fuck", "bitch", "crap")
# The excuse must be about the printer failing at the worst moment, not
# a general rant about printers or some other machine.
PRINTER_WORDS = ("printer",)
WORST_MOMENT_WORDS = (
    "depends on it",
    "about to",
    "deadline",
    "need",
    "needed",
    "when you",
)


def _is_single_sentence(line: str) -> bool:
    """True when the line is exactly one sentence.

    One terminal period, no sentence break (". ") inside, no other
    sentence terminator (! or ?), and no second clause pretending to
    be a sentence of its own.
    """
    if not line.endswith(".") or line.endswith(".."):
        return False
    body = line[:-1]  # strip the terminal period
    if ". " in body or "!" in line or "?" in line:
        return False
    return True


def validate(line: str) -> None:
    """Check the entry line against the competition rules.

    Format gates: non-blank, single line, 1-160 characters (the gate),
    exactly one sentence. Content gates: English ASCII text, family
    friendly, and an excuse about the printer failing when it is
    needed most -- it must name the printer and the worst moment.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not _is_single_sentence(line):
        raise ValueError("entry must be exactly one sentence")
    if not line.isascii():
        raise ValueError("entry must be English (ASCII) text")
    lowered = line.lower()
    if any(word in lowered for word in CRUDE_WORDS):
        raise ValueError("entry must be family friendly")
    if not any(word in lowered for word in PRINTER_WORDS):
        raise ValueError("entry must be an excuse about the printer")
    if not any(phrase in lowered for phrase in WORST_MOMENT_WORDS):
        raise ValueError(
            "entry must be about the printer failing when it is needed most"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write atomically (temp file in the same directory, then rename) so a
    # crash can never leave a half-written entry behind, then read the file
    # back and re-validate what actually landed on disk.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
