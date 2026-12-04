"""Planet Earth v2.0 Patch Notes entry.

Writes exactly one patch-note line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set), as required
by the make.fun bounty u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.

The program holds a shortlist of candidate lines, scores each one
against the judge's brief (genuine changelog voice first, then a
specific surprise, then a sharp idea underneath, then a straight
engineer's face), and ships the highest-scoring line. The shipped line
is then checked against the sealed gate (UTF-8 text, 1-180 characters,
one line, not only whitespace) and read back to prove what was written.

Standard library only. No network, no environment secrets, no input
files: everything the entry runs is in this repository.
"""

import os

# Candidates, each scored 0-5 on the judge's criteria, most important first:
#   voice   -- reads as a genuine Planet Earth v2.0 patch note
#   laugh   -- earns a real laugh through a specific surprise
#   idea    -- a sharp idea recasting something true and mildly annoying
#   face    -- keeps a straight engineer's face, no stand-up routine
#   economy -- spends its words on the turn, not on setup
CANDIDATES = [
    (
        "Fixed: birdsong volume no longer spikes to 100% at 4:47 AM; "
        "the dawn chorus now respects system quiet hours.",
        (5, 5, 5, 5, 4),
    ),
    (
        "Fixed: weekends now last the full 48 hours advertised; "
        "previously ended early due to a rounding error.",
        (5, 4, 4, 5, 4),
    ),
    (
        "Known issue: 'where did I put my keys' still returns no results; "
        "fix scheduled for a future release.",
        (5, 4, 4, 4, 4),
    ),
    (
        "Fixed: the sun no longer sets early without notice in winter; "
        "it now honours the published schedule.",
        (5, 3, 3, 5, 3),
    ),
]

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180


def pick_line() -> str:
    """Return the candidate with the highest total editorial score.

    Ties break toward the earliest candidate, so the choice is
    deterministic: the same program always ships the same line.
    """
    best_text, best_score = None, -1
    for text, scores in CANDIDATES:
        total = sum(scores)
        if total > best_score:
            best_text, best_score = text, total
    assert best_text is not None
    return best_text


def check_gate(text: str) -> None:
    """Enforce the sealed gate before anything is written."""
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise ValueError(f"line is {len(text)} chars, gate is 1-180")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")


def main() -> None:
    line = pick_line()
    check_gate(line)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    # Read it back and prove the file holds exactly the shipped line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    check_gate(written)
    assert written == line, "read-back mismatch"

    print(line)
    print(f"Wrote {len(line)} chars to {path} (gate: 1-180, single line)")


if __name__ == "__main__":
    main()
