"""Utility that captures one random note for the journal archive."""
from __future__ import annotations

from pathlib import Path

from solo_forge.harbor import Harbor


OUTPUT_PATH = Path("examples/latest_note.md")


def main(output: Path | None = None) -> None:
    """Print or persist a single note with a fixed seed so the sample stays stable."""
    harbor = Harbor()
    narrative = harbor.note(seed=77, theme="storyline playtest")
    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(narrative + "\n", encoding="utf-8")
    else:
        print(narrative)


if __name__ == "__main__":
    main(OUTPUT_PATH)
