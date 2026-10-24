"""Unit tests for the small string helpers in termstory.parser."""
from termstory import parser


def test_quotes_balanced_ignores_escaped_quotes():
    assert parser._quotes_balanced(r'echo \"hi') is True
    assert parser._quotes_balanced('echo "hi') is False
