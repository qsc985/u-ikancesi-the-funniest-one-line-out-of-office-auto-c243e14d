"""The Funniest One-Line Out-of-Office Auto-Reply — make.fun program/v1 entry.

Writes exactly one line to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
Pure standard library only; no dependencies, no network.
"""

import os

# The joke: it starts as a perfectly professional auto-reply, then quietly
# admits the real reason "urgent" emails can wait — emergencies are above
# this pay grade. Stripped of filler ("please", "currently") so the timing
# stays tight, and the last two words land the punchline: the sender is
# not just away from work, they are finally calm because of it.
LINE = (
    "Out of office until Monday — for emergencies, contact someone whose "
    "salary justifies emergencies; I am unreachable and emotionally "
    "regulated."
)

assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
