"""CLI entrypoint that orchestrates the solo update."""
from __future__ import annotations

import json
import sys
from dataclasses import asdict

from fire import Fire

from .generator import ProjectUpdate, fresh_update


class Harbor:
    """Thin wrapper that exposes the generator."""

    def snapshot(self, mood: str | None = None, seed: int | None = None) -> str:
        """Return a JSON string representing the latest entry."""
        update: ProjectUpdate = fresh_update(mood=mood, seed=seed)
        record = asdict(update)
        json_record = json.dumps(record, indent=2, ensure_ascii=False)
        print(json_record)
        return json_record


def main(argv: list[str] | None = None) -> None:
    """Fire-compatible entrypoint."""
    Fire(Harbor, command=argv)


def cli() -> None:
    """Expose entrypoint for packaging tools."""
    main(sys.argv[1:])
