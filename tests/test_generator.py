from solo_forge.generator import THEMES, MOODS, fresh_update, ProjectUpdate


def test_fresh_update_structure():
    entry = fresh_update(seed=42)
    assert isinstance(entry, ProjectUpdate)
    assert entry.theme in THEMES
    assert entry.mood in MOODS
    assert isinstance(entry.lesson, str) and entry.lesson
    assert isinstance(entry.highlight, str) and entry.highlight
    assert len(entry.blockers) == 2
    assert len(entry.next_steps) == 2


def test_invalid_mood_raises():
    try:
        fresh_update(mood="nervous")
        assert False, "Expected ValueError when mood is invalid"
    except ValueError as exc:
        assert "Unknown mood" in str(exc)


def test_invalid_theme_raises():
    try:
        fresh_update(theme="holiday mode")
        assert False, "Expected ValueError when theme is invalid"
    except ValueError as exc:
        assert "Unknown theme" in str(exc)
