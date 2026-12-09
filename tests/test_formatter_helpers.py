"""Unit tests for the text helpers in termstory.formatter."""
from termstory import formatter
from termstory.models import Command


def test_display_len_counts_wide_characters_twice():
    assert formatter.display_len("ab") == 2
    assert formatter.display_len("日本") == 4


def test_display_len_ignores_ansi_codes():
    assert formatter.display_len("\x1b[31mred\x1b[0m") == 3


def test_classify_command_groups_related_tools():
    assert formatter.classify_command("gh pr list") == "git"
    assert formatter.classify_command("pnpm install") == "npm"
    assert formatter.classify_command("NANO file") == "vim"


def test_classify_command_unknown_and_empty():
    assert formatter.classify_command("terraform plan") == "terraform"
    assert formatter.classify_command("   ") == "other"


def test_format_time_without_timestamp():
    assert formatter.format_time(None) == "In progress"


def test_extract_files_counts_editor_targets():
    cmds = [Command(timestamp=1, command="vim src/a.py"),
            Command(timestamp=2, command="code -r a.py"),
            Command(timestamp=3, command="cat b.py")]
    assert formatter.extract_files_from_commands(cmds) == {"a.py": 2}


def test_extract_files_skips_current_directory():
    assert formatter.extract_files_from_commands([Command(timestamp=1, command="code .")]) == {}


def test_make_visual_bar_clamps_to_width():
    bar = formatter.make_visual_bar(50, 10, width=4)
    assert bar.count("█") == 4
    assert "░" not in bar


def test_highlight_query_marks_every_match():
    text = formatter.highlight_query("Git and git", "GIT")
    assert [(s.start, s.end) for s in text.spans] == [(0, 3), (8, 11)]


def test_split_command_chain_operators():
    assert formatter.split_command_chain("a && b || c; d") == ["a", "b", "c", "d"]
