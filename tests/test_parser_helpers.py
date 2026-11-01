"""Unit tests for the small string helpers in termstory.parser."""
from termstory import parser


def test_quotes_balanced_ignores_escaped_quotes():
    assert parser._quotes_balanced(r'echo \"hi') is True
    assert parser._quotes_balanced('echo "hi') is False


def test_quotes_balanced_counts_each_quote_type():
    assert parser._quotes_balanced("""echo "a" 'b'""") is True
    assert parser._quotes_balanced("""echo "a" 'b""") is False


def test_quotes_balanced_empty_string():
    assert parser._quotes_balanced("") is True


def test_strip_trailing_continuation_odd_and_even_runs():
    assert parser._strip_trailing_continuation("docker ps" + "\\") == "docker ps"
    assert parser._strip_trailing_continuation("docker ps" + "\\" * 2) == "docker ps" + "\\" * 2


def test_strip_trailing_continuation_keeps_drive_path():
    assert parser._strip_trailing_continuation("ls C:" + "\\") == "ls C:" + "\\"


def test_clean_command_joins_continued_lines():
    assert parser.clean_command("docker run \\\n  -it \\\n  alpine") == "docker run -it alpine"


def test_clean_command_whitespace_only_is_none():
    assert parser.clean_command("  \t\n ") is None


def test_clean_command_drops_multiplexer_hooks():
    assert parser.clean_command("zellij setup --check") is None
    assert parser.clean_command("tmux set-environment FOO bar") is None
