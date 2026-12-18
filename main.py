"""One Line: The Fridge at Midnight.

Writes a single original one-sentence joke (at most 280 characters)
to /output/entry.txt, where the competition's sealed scorer and judge
read it. No input, no network, no dependencies: the line is the entry.
"""

import os
import sys

# The grader mounts a writable /output directory; when running locally
# without one, fall back to an output folder beside this file so the
# program can be smoke-tested anywhere.
DEFAULT_OUTPUT_DIR = "/output"
FALLBACK_OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
ENTRY_FILENAME = "entry.txt"
MAX_CHARACTERS = 280

# The entry: one sentence, one scene, one twist. The setup is the most
# ordinary midnight errand there is; the payoff reframes the fridge's
# contents as residents with seniority over the person who stocked them.
LINE = (
    "I opened the fridge at midnight for water and walked in on the "
    "leftovers' tenants' meeting, where the three-day-old rice, as the "
    "oldest resident, was proposing my eviction."
)


def choose_output_dir() -> str:
    """Return /output when it exists or can be created, else the fallback."""
    try:
        os.makedirs(DEFAULT_OUTPUT_DIR, exist_ok=True)
        if os.access(DEFAULT_OUTPUT_DIR, os.W_OK):
            return DEFAULT_OUTPUT_DIR
    except OSError:
        pass
    os.makedirs(FALLBACK_OUTPUT_DIR, exist_ok=True)
    return FALLBACK_OUTPUT_DIR


def main() -> int:
    line = LINE.strip()
    if not line or len(line) > MAX_CHARACTERS:
        print(f"entry must be 1-{MAX_CHARACTERS} characters", file=sys.stderr)
        return 1
    path = os.path.join(choose_output_dir(), ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
