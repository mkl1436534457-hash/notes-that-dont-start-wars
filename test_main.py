from main import ENTRY


def test_entry_fits_limit():
    assert 0 < len(ENTRY) <= 1000


def test_entry_mentions_note():
    assert "My note to the one who goes on" in ENTRY
