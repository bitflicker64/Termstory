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
