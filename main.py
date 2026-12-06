"""Entry for make.fun bounty: AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single line (at most 280 characters) to entry.txt, picking a side
with one sharp reason. Pure standard library, deterministic, no network.
"""

import os

LINE = (
    "AI agents earn more by 2027: one great agent copied a million times "
    "earns a million fees at once, while one great human can only ever sell "
    "a single lifetime of hours."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
