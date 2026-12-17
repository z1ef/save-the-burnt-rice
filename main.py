"""Save the burnt rice: write a short three-step rescue to entry.txt.

The pot is scorched at the bottom but the top layer is still good.
This little program just puts the rescue steps on paper for the judge:
cool the pot so cooking stops, lift the clean rice away from the
char without stirring, then let a damp towel pull off the burnt
smell while the grains stay loose.
"""

import os
from pathlib import Path


def rescue_steps():
    """Return the three rescue steps, in order, as plain sentences."""
    return [
        "1. Off the heat: stand pot in 2cm cold water 1 min, lid on: cooking stops, steam loosens it.",
        "2. Spoon off the top 2/3 into a warm bowl; stop 1cm above the scorch. Never stir or scrape.",
        "3. Cover with a damp towel 5 min, then fluff. It traps burnt smell; grains stay separate.",
    ]


def output_folder():
    """Where the entry belongs: MAKEFUN_OUTPUT_DIR, else /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def main():
    # One file, written the same way every run: the steps joined by
    # single newlines with one trailing newline, UTF-8 throughout.
    # The folder itself is left alone apart from creating it if the
    # grader has not already mounted it.
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    text = "\n".join(rescue_steps()) + "\n"
    (folder / "entry.txt").write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
