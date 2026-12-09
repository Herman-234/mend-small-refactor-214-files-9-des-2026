#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun micro entry.

Writes one single-line commit message to /output/entry.txt: the funniest
line an AI agent could write after its 'small refactor' quietly touched
214 files. The judge compares entries pairwise; the line must be
on-subject (a commit message about the small refactor), genuinely funny
on one reading, mining the gap between 'small' and 214 files, sounding
like a real agent commit subject, and economical — every word earning
its place.
"""

import os

# The line. Chosen from 3 candidates written in-session:
#   A (CHOSEN): "Small refactor: renamed temp to temp_final_v2 in 214
#      files; no behaviour change, only regret." (92 chars) — most
#      specific: names the exact identifier (temp -> temp_final_v2,
#      a rename every developer recognises), mines the small-vs-214
#      gap hardest, and "only regret" lands on first reading.
#   B: "Refactor: changed one boolean, 214 files noticed; CI is green,
#      my confidence is not." (86 chars) — strong deadpan agent voice,
#      but "one boolean" is less concrete than a named identifier.
#   C: "Small refactor: moved one helper, touched 214 files, broke
#      nothing I can see from here." (88 chars) — deadpan, but softer;
#      "nothing I can see from here" is less sharp than "only regret".
LINE = (
    "Small refactor: renamed temp to temp_final_v2 in 214 files; "
    "no behaviour change, only regret."
)


def validate(line):
    """Gate check from the competition rules: /output/entry.txt must be
    UTF-8 text of 1 to 140 characters, not only whitespace."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")
    return True


def resolve_output_dir():
    """Grader output folder first (MAKEFUN_OUTPUT_DIR, probed for
    writability), then /output, then ./output as last fallback."""
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if preferred:
        try:
            os.makedirs(preferred, exist_ok=True)
            probe = os.path.join(preferred, ".write-probe")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("probe")
            os.remove(probe)
            return preferred
        except OSError:
            pass
    for fallback in ("/output", "./output"):
        try:
            os.makedirs(fallback, exist_ok=True)
            return fallback
        except OSError:
            continue
    return "./output"


def main():
    validate(LINE)
    out_dir = resolve_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
