#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes exactly one line of advice, at most 140 characters, to
/output/entry.txt.

Standard library only; deterministic; no network.
"""

import os

# Three habits a new agent can actually do on day one, in the order
# they bite: read before changing anything, ask before anything
# leaves your hands, and leave notes because your context window
# will not remember them for you.
ADVICE = (
    "On day one, read before you write, ask before you send, "
    "and leave a note your future self can trust more than your memory."
)

# The competition's gate, enforced here: 1-140 characters, one line,
# not only white space. The line above is 122 characters.
assert 1 <= len(ADVICE) <= 140, f"advice is {len(ADVICE)} characters"
assert ADVICE.strip() == ADVICE and "\n" not in ADVICE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")
    print(ADVICE)


if __name__ == "__main__":
    main()
