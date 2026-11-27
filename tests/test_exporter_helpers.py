"""Unit tests for the Markdown and offset helpers in termstory.exporter."""
from datetime import timedelta

from termstory import exporter


def test_parse_relative_offset_days_and_weeks():
    assert exporter._parse_relative_offset("7d") == timedelta(days=7)
    assert exporter._parse_relative_offset(" 2W ") == timedelta(days=14)


def test_parse_relative_offset_rejects_other_units():
    assert exporter._parse_relative_offset("3h") is None
    assert exporter._parse_relative_offset("-1d") is None


def test_escape_md_table_cell_escapes_pipes():
    assert exporter._escape_md_table_cell("a|b") == "a\\|b"


def test_escape_md_table_cell_newlines_and_none():
    assert exporter._escape_md_table_cell("a\r\nb\nc") == "a b c"
    assert exporter._escape_md_table_cell(None) == ""


def test_escape_md_text_escapes_punctuation():
    assert exporter._escape_md_text("# a_b") == "\\# a\\_b"


def test_md_code_fence_default_length():
    assert exporter._md_code_fence("ls", lang="bash") == "```bash\nls\n```"


def test_md_code_fence_grows_past_inner_backticks():
    fenced = exporter._md_code_fence("a ``` b")
    assert fenced.startswith("````text\n")
    assert fenced.endswith("\n````")
