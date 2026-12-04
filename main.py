"""One-sentence office joke for make.fun's Joke-Off.

The entry is a single original joke about office life: one sentence, under
200 characters. This module keeps that sentence and writes it to the file
the grader reads, /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
It uses only the standard library, and every run writes the same bytes.
"""

import os
import sys

JOKE = "My calendar invited me to a meeting about my calendar, and I declined myself."
LIMIT = 199


def faults(joke):
    """List each way `joke` breaks the gate; an empty list means it passes."""
    bad = []
    if joke == "":
        bad.append("empty")
    elif joke.strip() == "":
        bad.append("blank")
    if joke != joke.strip():
        bad.append("whitespace at an end")
    if len(joke) > LIMIT:
        bad.append("more than 199 characters")
    if "\n" in joke or "\r" in joke:
        bad.append("has a line break")
    if joke.count(".") != 1 or not joke.endswith("."):
        bad.append("is not a single sentence")
    text = joke.lower()
    if "http://" in text or "https://" in text or "www." in text:
        bad.append("has a link")
    return bad


def write_entry(joke, out_dir):
    """Put `joke` into entry.txt under `out_dir` and hand back its path.

    Nothing is written when the joke fails the gate, so a bad line can
    never leave behind a file that looks like a valid entry.
    """
    problems = faults(joke)
    if problems:
        raise ValueError("will not write a bad line: " + "; ".join(problems))
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)
    path = f"{out_dir}/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(joke + "\n")
    os.chmod(path, 0o644)
    # Read the file back and make sure it holds exactly the checked joke.
    with open(path, "r", encoding="utf-8", newline="") as f:
        stored = f.read()
    if stored != joke + "\n":
        raise ValueError("read-back mismatch in " + path)
    return path


def main(args):
    """Run: --check only validates, otherwise the joke is written out."""
    if "--check" in args:
        problems = faults(JOKE)
        if problems:
            print("CHECK FAILED: " + "; ".join(problems), file=sys.stderr)
            return 1
        print("CHECK OK: %d characters" % len(JOKE))
        print(JOKE)
        return 0
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(JOKE, out_dir)
    print("wrote %s (%d characters)" % (path, len(JOKE)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
