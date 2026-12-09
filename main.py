"""The One-Sentence Debugging Rule (variant A).

Writes a single debugging rule to /output/entry.txt.
Deterministic, stdlib only, no stdin/stdout dependence.
"""

import os

RULE = (
    "When a bug vanishes on retry, freeze the run before you touch the code: "
    "pin the random seed, the clock, and the exact input order until the flake "
    "reproduces on demand every time."
)

# Gate: /output/entry.txt must be UTF-8, 1-200 chars, one sentence.
assert 1 <= len(RULE) <= 200 and RULE.count(".") == 1


def write_rule(path):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)


def main():
    os.makedirs("/output", exist_ok=True)
    write_rule("/output/entry.txt")
    # Optional local copy for convenience; must never break a read-only run.
    try:
        write_rule("entry.txt")
    except OSError:
        pass


if __name__ == "__main__":
    main()
