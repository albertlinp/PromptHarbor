# SoloForge Journal

SoloForge Journal is a lightweight CLI companion for solo builders who want to document intermittent project bursts, stitch together progress notes, and keep a personal idea bank ready for future sprints. It emphasizes tooling for asynchronous solo work so you can reconstruct what you worked on without needing a complex process.

## Features

- Generate a themed project update with randomized status, blockers, and next steps.
- Record short logs tied to a single sprint entry.
- Offer quick prompts that help capture lessons learned or tasks for the next session.

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the generator to see a new log entry:
   ```bash
   python -m solo_forge.harbor --mood reflective
   ```
3. Use `--seed` to reproduce increments for testing or journaling.

## Usage Examples

### Snapshot for tooling

```bash
python -m solo_forge.harbor snapshot --theme "maintenance sprint" --seed 11
```

The CLI emits a structured JSON payload (mood, theme, blockers, next steps, lesson and highlight), which makes it easy to pipe into your personal notes.

### Note for quick retrospectives

```bash
python -m solo_forge.harbor note --theme "research playtime"
```

`note` prints a human-friendly digest that lists the pillar focus, the latest lesson, highlight, blockers, and next steps—ideal for logging a five minute recap after an evening session.

## Development Flow

SoloForge Journal is purposely simple: every tweak is a short solo burst that adds a visible improvement. That means running `note` after each experiment, copying the output into a working log, and letting the printout double as release notes. Whenever a pattern crystallizes (new theme, highlight, or blocker), it gets codified back in `src/solo_forge` so the CLI keeps evolving.

## Samples

- `examples/latest_note.md` keeps a pinned copy of a note, so future tweaks can be checked against a known output.
- `scripts/generate_sample.py` shows how the CLI can seed a stable recap and persist it, which makes the generator easier to inspect without running the whole suite.

## Culture

This repo is intentionally light—no heavy orchestration, just a personal log generator for nights and weekends. Keep tweaks small, keep the tone human.

See `HISTORY.md` for the backlog of changes and the way the project has evolved from one weekend sprint to another.
