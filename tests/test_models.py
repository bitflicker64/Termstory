"""Unit tests for the dataclasses in termstory.models."""
from termstory.models import Command, Session


def _session(start, duration=0, project_id=None, commands=None, **kw):
    return Session(id=None, start_time=start, end_time=start + duration,
                   duration_seconds=duration, project_id=project_id,
                   commands=commands or [], **kw)


def test_session_project_ids_are_distinct():
    cmds = [Command(timestamp=i, command="x", project_id=p) for i, p in enumerate([1, 2, 1, None])]
    assert _session(0, commands=cmds).project_ids == {1, 2}


def test_session_duration_readable():
    assert _session(0, duration=8100).duration_readable == "2h 15m"


def test_session_date_str_is_cached():
    s = _session(1_700_000_000)
    first = s.date_str
    s.start_time = 0
    assert s.date_str == first
