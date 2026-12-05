"""Write the entry for make.fun's "The Missing Deadline Excuse-Off".

The program emits exactly one sentence: the excuse an AI coding agent
gives for missing its deadline. It validates the sentence against the
competition's gate before writing it, then reads the file back and
confirms it holds exactly that sentence and nothing else.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output/entry.txt)
"""

import os
import sys

EXCUSE = (
    "Sorry \u2014 I confidently rewrote the entire codebase overnight, "
    "then discovered at dawn that I had been editing my own apology draft."
)

MAX_CHARS = 200
MAX_WORDS = 30
TERMINATORS = ".!?"


def problems(text):
    """Return a list of gate failures for `text`; empty means it passes."""
    found = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if len(text) < 1:
        found.append("entry is empty")
    if len(text) > MAX_CHARS:
        found.append("entry is %d characters, over the %d limit"
                     % (len(text), MAX_CHARS))
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("entry spans more than one line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        found.append("entry holds a control character")
    if "  " in text:
        found.append("entry holds a double space")
    if not text or text[-1] not in TERMINATORS:
        found.append("entry does not end with terminal punctuation")
    if not any(ch.isalpha() for ch in text):
        found.append("entry holds no letter")
    if len(text.split()) > MAX_WORDS:
        found.append("entry is over %d words" % MAX_WORDS)
    return found


def emit(text):
    """Write `text` to entry.txt and read it back; 0 on success, 1 on failure."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        print("read-back mismatch: file does not hold the entry",
              file=sys.stderr)
        return 1

    print("wrote %s (%d characters, %d words)"
          % (target, len(text), len(text.split())))
    return 0


def main():
    faults = problems(EXCUSE)
    if faults:
        for fault in faults:
            print("gate rejected: " + fault, file=sys.stderr)
        return 1

    return emit(EXCUSE)


if __name__ == "__main__":
    sys.exit(main())
