"""Invent a Word We Need.

Writes one invented English word together with its one-line
definition to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library only; deterministic output.

The word: "draftghost" -- the long reply you type, then delete,
and never send. Everyone has written one: a careful paragraph
poured into a message box, read back twice, then erased instead
of sent. It names the message that haunts you afterwards, the
thing you almost said. The gap is real -- English has "unsent"
for the message, but no word for the reply that died in the box.
"""

import os

ENTRY = "draftghost \u2014 the long reply you type, then delete, and never send."


def entry_output_path():
    """Return the entry output path, honouring MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def validate_entry(entry):
    """Check the entry satisfies the bounty gate: 1-140 chars, not blank.

    The entry is one line: word, em dash, definition. An internal
    newline would split it into two lines and break the gate, so it
    is refused here rather than at grading time.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > 140:
        raise ValueError("entry must be at most 140 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if " \u2014 " not in entry:
        raise ValueError("entry must hold word, em dash, definition")
    return entry


def main():
    entry = validate_entry(ENTRY)
    path = entry_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
