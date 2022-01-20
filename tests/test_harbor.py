import json

from solo_forge.harbor import Harbor


def test_note_highlights_theme_and_blockers():
    harbor = Harbor()
    note = harbor.note(theme="new feature experiment", mood="calm", seed=12)
    assert "New Feature Experiment" in note
    assert "Blockers:" in note
    assert "Next:" in note


def test_snapshot_is_tunable():
    harbor = Harbor()
    payload = harbor.snapshot(theme="maintenance sprint", seed=5)
    parsed = json.loads(payload)
    assert parsed["theme"] == "maintenance sprint"
    assert isinstance(parsed["blockers"], list)
