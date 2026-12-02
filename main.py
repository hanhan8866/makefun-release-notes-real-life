"""Write the one-line entry for this make.fun Mini to /output/entry.txt.

Stdlib only. No network, no clock, no reads outside this file.
"""

from pathlib import Path

# The entry is exactly one line; the judge reads it as written.
ENTRY = "v2.1.0: Fixed the fridge light staying on. Breaking change: leftovers now expire faster. Known issue: Mondays have no snooze button. Update at your own risk."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Write ENTRY to OUT, creating the output directory if needed."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
