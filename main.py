"""
One-line Yelp review by a game character about its player.

The character mocks potion hoarding, dying to a tutorial
slime, and having its death cutscene skipped in shame.
"""

from pathlib import Path

ENTRY = (
    "★★☆☆☆ Hoards 400 potions for a 'harder boss,' dies to a "
    "tutorial slime, then skips my death cutscene like I "
    "embarrassed him. Respawn not recommended."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    """Write the character's two-star review to the output file."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
