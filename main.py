"""The One-Sentence Office Joke-Off — one original office-life joke.

Writes exactly one line (under 200 characters, a single sentence) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set.
Pure Python standard library, deterministic: the same line on every run,
no input, no network, no randomness, no clock.
"""

import os
import sys

LINE = "My calendar invited me to a meeting about my calendar, and I declined myself."

MAX_CHARS = 199  # the grader gate: /output/entry.txt is 1 to 199 characters


def problems(line):
    """Return a list of gate problems with `line`, or [] when it is valid."""
    found = []
    if line == "":
        found.append("empty")
    if line != line.strip():
        found.append("leading or trailing whitespace")
    if line.strip() == "":
        found.append("only whitespace")
    if len(line) > MAX_CHARS:
        found.append("over 199 characters")
    if "\n" in line or "\r" in line:
        found.append("contains a line break")
    if line.count(".") != 1 or not line.endswith("."):
        found.append("not exactly one sentence")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        found.append("contains a link")
    return found


def write_entry(out_dir):
    """Write LINE to entry.txt inside out_dir and return the path.

    Refuses to write anything when the line fails the gate checks, so a
    bad line can never produce a file that looks like a valid entry.
    """
    bad = problems(LINE)
    if bad:
        raise ValueError("refusing to write invalid line: " + "; ".join(bad))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Read back and confirm the file holds exactly the validated line.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise ValueError("read-back mismatch in " + path)
    return path


def main(argv):
    """Entry point: --check validates without writing, else writes the line."""
    if "--check" in argv:
        bad = problems(LINE)
        if bad:
            print("CHECK FAILED: " + "; ".join(bad), file=sys.stderr)
            return 1
        print("CHECK OK: %d characters" % len(LINE))
        print(LINE)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(out_dir)
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
