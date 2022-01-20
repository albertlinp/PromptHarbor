"""CLI entrypoint that orchestrates the solo update."""
from __future__ import annotations

import json
import sys
from dataclasses import asdict

from fire import Fire

from .generator import ProjectUpdate, fresh_update


def _render_entry(entry: ProjectUpdate) -> str:
    blockers = ", ".join(entry.blockers)
    next_steps = ", ".join(entry.next_steps)
    return "\n".join(
        [
            f"[{entry.theme.title()}] {entry.mood}",
            f"Pillar focus: {entry.pillar}",
            f"Highlight: {entry.highlight}",
            f"Lesson: {entry.lesson}",
            f"Blockers: {blockers}",
            f"Next: {next_steps}",
        ]
    )


class Harbor:
    """Thin wrapper that exposes the generator."""

    def snapshot(
        self,
        theme: str | None = None,
        mood: str | None = None,
        seed: int | None = None,
    ) -> str:
        """Return a JSON string representing the latest entry."""
        update: ProjectUpdate = fresh_update(theme=theme, mood=mood, seed=seed)
        record = asdict(update)
        json_record = json.dumps(record, indent=2, ensure_ascii=False)
        print(json_record)
        return json_record

    def note(
        self,
        theme: str | None = None,
        mood: str | None = None,
        seed: int | None = None,
    ) -> str:
        """Provide a human-readable summary of the next solo burst."""
        entry = fresh_update(theme=theme, mood=mood, seed=seed)
        narrative = _render_entry(entry)
        print(narrative)
        return narrative


def main(argv: list[str] | None = None) -> None:
    """Fire-compatible entrypoint."""
    Fire(Harbor, command=argv)


def cli() -> None:
    """Expose entrypoint for packaging tools."""
    main(sys.argv[1:])
