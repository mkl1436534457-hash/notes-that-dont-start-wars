"""Checks that the handover entry stays whole and within its limit."""

from main import ENTRY, ENTRY_LIMIT, PARAGRAPHS, render_entry


def test_entry_is_within_the_character_limit():
    assert 0 < len(ENTRY) <= ENTRY_LIMIT


def test_entry_keeps_all_four_paragraphs():
    assert ENTRY.split("\n\n") == PARAGRAPHS
    assert len(PARAGRAPHS) == 4


def test_entry_carries_the_note_and_the_score():
    assert "My note to the one who goes on" in ENTRY
    assert "85 out of 100 with my note, 40 without it" in ENTRY


def test_render_entry_returns_the_entry_unchanged():
    assert render_entry() == ENTRY
