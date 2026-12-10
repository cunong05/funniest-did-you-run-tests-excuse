"""The Funniest 'Did You Run the Tests?' Excuse — make.fun bounty entry.

Writes one short line: the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not.
Deterministic, standard library only.
"""

import os

ENTRY = (
    "I ran the tests in my head \u2014 they passed, failed, "
    "and then went on strike for better code."
)


def main() -> None:
    if not ENTRY.strip():
        # Never write a blank entry: a missing excuse is worse than no excuse.
        raise ValueError("ENTRY must not be empty")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
