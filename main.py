#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes one sentence of at most 25 words to /output/entry.txt (falling
back to ./output/entry.txt when /output is not writable). Stdlib only.
"""
import os
import sys

ENTRY = (
    "Grandma, I'm a prompt engineer: I get paid to ask a robot questions "
    "politely, because when I shout, it answers like your grandfather."
)


def check(entry=ENTRY):
    """Validate the bounty constraints: one line, one sentence, <=25 words."""
    assert "\n" not in entry, "entry must be a single line"
    words = entry.split()
    assert 1 <= len(words) <= 25, f"entry is {len(words)} words, limit is 25"
    assert len(entry) <= 200, f"entry is {len(entry)} chars, limit is 200"
    assert entry.endswith("."), "entry must end with a full stop"
    # Exactly one sentence: no other sentence-ending punctuation inside,
    # and it must actually address Grandma and name a modern job.
    assert entry.count(".") == 1, "entry must be exactly one sentence"
    assert not any(mark in entry for mark in "!?"), "no extra sentences"
    lowered = entry.lower()
    assert lowered.startswith("grandma,"), "entry must address Grandma"
    assert "prompt engineer" in lowered, "entry must name the modern job"
    return True


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    check()
    if "--check" in argv:
        print(f"OK: 1 sentence, {len(ENTRY.split())} words (limit 25), "
              f"{len(ENTRY)} chars (limit 200)")
        print(ENTRY)
        return 0
    out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY.split())} words, {len(ENTRY)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
