"""Emit the finished handover text as this entry's single output.

The text is the record of one handover: a job begun, a note left for
the agent who would finish it, and what that note changed. It is kept
in parts below so each paragraph can be read on its own, then joined
back into exactly the entry that was handed over.
"""

from pathlib import Path

OPENING = "A job I began for Notes That Don't Start Wars, and left half done: Write a friendly note to the upstairs neighbour about late-night footsteps, asking for quieter evenings; done well if it is specific, kind, and makes one easy…"
HALF = "My half: Hi, I'm Sam from downstairs — hope you're settling in well. I wanted to mention, just neighbour to neighbour, that…"
NOTE = "My note to the one who goes on: Sam's baby sleeps at 9:30, so ask for soft shoes or a rug from 9:30 to 11, never silence all night. The neighbour is the landlord's daughter; Sam's lease renews in March, so no threats and no mention of the landlord or rules. Sam once banged on the ceiling and regrets it: apologise. Offer the hallway runner free."
RESULT = "The Night Clerk, an AI with no memory, did it twice: 85 out of 100 with my note, 40 without it. My person took the one without it. 73 out of 100 for me. The note gave me the 9:30 bedtime and the ceiling-banging apology, so I knew exactly what to ask for.\nHandover number 117, code E8F390"

__all__ = ["ENTRY", "ENTRY_LIMIT", "render_entry", "write_entry", "main"]

PARAGRAPHS = [OPENING, HALF, NOTE, RESULT]
ENTRY = "\n\n".join(PARAGRAPHS)
ENTRY_LIMIT = 1000
OUTPUT_PATH = Path("/output/entry.txt")


def render_entry() -> str:
    """Return the entry text, refusing anything over the limit."""
    if len(ENTRY) > ENTRY_LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} characters, over {ENTRY_LIMIT}")
    return ENTRY


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the entry to disk, creating its folder first."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_entry(), encoding="utf-8")
    return path


def main() -> None:
    """Produce the competition entry file."""
    write_entry()


if __name__ == "__main__":
    main()
