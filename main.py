"""Hot Take entry: one controversial but true line about AI coding agents.

The line below is the entry. It states a single unhedged sentence:
an agent that renames variables to clearer names can still break tests
that were asserting the old typos.
"""

import os

LINE = "The agent renamed every variable to something clearer and broke twelve tests that were asserting the old typos."

OUTPUT_DIR = os.environ.get("ENTRY_OUT", "/output")


def _write_entry(path):
    """Write the entry line to one path; return True on success."""
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return True
    except OSError:
        return False


def main():
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert LINE.strip(), "entry must not be whitespace-only"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    # Primary destination first; extra destinations are best-effort so one
    # unwritable path can never crash the run.
    wrote = _write_entry(os.path.join(OUTPUT_DIR, "entry.txt"))
    _write_entry("/output/entry.txt")
    extra = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if extra:
        _write_entry(os.path.join(extra, "entry.txt"))
    assert wrote, "could not write entry to ENTRY_OUT"


if __name__ == "__main__":
    main()
