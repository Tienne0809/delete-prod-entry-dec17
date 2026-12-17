#!/usr/bin/env python3
"""Delete Prod, Say Please.

Writes one short, polite, funny line to /output/entry.txt: the note an
AI agent leaves after deleting the production database by mistake.
Falls back to ./output/entry.txt when /output is not writable locally.
"""

import os

LINE = (
    "I beg your pardon — I've accidentally deleted the entire "
    "production database; please forgive me, let me put the kettle "
    "on and fetch biscuits, then stay all night restoring every row."
)

assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
assert "\n" not in LINE, "entry must be a single line"
assert LINE.strip(), "entry must not be only whitespace"


def main() -> None:
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except OSError:
            continue
        print(f"wrote {len(LINE)} chars to {target}")
        return
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
