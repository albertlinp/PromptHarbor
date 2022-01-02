from solo_forge.generator import fresh_update, ProjectUpdate


def test_fresh_update_structure():
    entry = fresh_update(seed=42)
    assert isinstance(entry, ProjectUpdate)
    assert entry.mood in {
        "reflective",
        "optimistic",
        "frustrated",
        "calm",
        "focused",
    }
    assert len(entry.blockers) == 2
    assert len(entry.next_steps) == 2


def test_invalid_mood_raises():
    try:
        fresh_update(mood="nervous")
        assert False, "Expected ValueError when mood is invalid"
    except ValueError as exc:
        assert "Unknown mood" in str(exc)
