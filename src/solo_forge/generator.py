"""Core helpers that craft solo project updates."""
from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Iterable, List, Tuple

PROJECT_PILLARS = [
    "Exploration",
    "Experiment",
    "Retention",
    "Automation",
    "Playtest",
]

MOODS = [
    "reflective",
    "optimistic",
    "frustrated",
    "calm",
    "focused",
]

BLOCKERS = [
    "stacking meetings",
    "waiting on API access",
    "handling edge cases for i18n",
    "reworking the demo flow",
    "chasing down flaky tests",
]

NEXT_STEPS = [
    "map the onboarding checklist",
    "write a small sample story",
    "stabilize the generator output",
    "capture screenshots",
    "break the backlog into tiny tickets",
]

THEMES = [
    "maintenance sprint",
    "new feature experiment",
    "cleanup weekend",
    "research playtime",
    "demo polish",
]

LESSONS = [
    "units need better isolation in the branch harness",
    "bookkeeping docs are the only way to track sporadic bursts",
    "a short timebox keeps experiments from spiraling",
    "logging the blockers helps pivot faster",
    "swapping a test double saved a full afternoon",
]

HIGHLIGHTS = [
    "shipped a reusable status blurb",
    "cracked the git hooks for personal logs",
    "captured a clean screen recording of the flow",
    "handed off notes to myself for the next weekend sprint",
    "toyed with new idea for project prompts",
]

@dataclass(frozen=True)
class ProjectUpdate:
    mood: str
    pillar: str
    blockers: List[str]
    next_steps: List[str]


def _random_choices(source: Iterable[str], limit: int) -> List[str]:
    pool = list(source)
    random.shuffle(pool)
    return pool[:limit]


def fresh_update(mood: str | None = None, seed: int | None = None) -> ProjectUpdate:
    """Create a miniature update for solo work."""
    if mood and mood not in MOODS:
        raise ValueError(f"Unknown mood: {mood}")
    if seed is not None:
        random.seed(seed)
    chosen_mood = mood or random.choice(MOODS)
    pillar = random.choice(PROJECT_PILLARS)
    return ProjectUpdate(
        mood=chosen_mood,
        pillar=pillar,
        blockers=_random_choices(BLOCKERS, 2),
        next_steps=_random_choices(NEXT_STEPS, 2),
    )
