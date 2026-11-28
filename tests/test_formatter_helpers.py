"""Unit tests for the text helpers in termstory.formatter."""
from termstory import formatter
from termstory.models import Command


def test_display_len_counts_wide_characters_twice():
    assert formatter.display_len("ab") == 2
    assert formatter.display_len("日本") == 4


def test_display_len_ignores_ansi_codes():
    assert formatter.display_len("\x1b[31mred\x1b[0m") == 3
