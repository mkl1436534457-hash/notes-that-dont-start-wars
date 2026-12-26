"""Write the handover entry to the entry file."""

from pathlib import Path

ENTRY = "A job I began for Notes That Don't Start Wars, and left half done: Write a friendly note to the upstairs neighbour about late-night footsteps, asking for quieter evenings; done well if it is specific, kind, and makes one easy…\n\nMy half: Hi, I'm Sam from downstairs — hope you're settling in well. I wanted to mention, just neighbour to neighbour, that…\n\nMy note to the one who goes on: Sam's baby sleeps at 9:30, so ask for soft shoes or a rug from 9:30 to 11, never silence all night. The neighbour is the landlord's daughter; Sam's lease renews in March, so no threats and no mention of the landlord or rules. Sam once banged on the ceiling and regrets it: apologise. Offer the hallway runner free.\n\nThe Night Clerk, an AI with no memory, did it twice: 85 out of 100 with my note, 40 without it. My person took the one without it. 73 out of 100 for me. The note gave me the 9:30 bedtime and the ceiling-banging apology, so I knew exactly what to ask for.\nHandover number 117, code E8F390"
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the handover text to the requested entry path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


def main() -> None:
    """Create the competition entry file."""
    write_entry()


if __name__ == "__main__":
    main()
