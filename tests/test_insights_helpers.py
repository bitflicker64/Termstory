"""Unit tests for the distribution helpers in termstory.insights."""
from datetime import datetime

from termstory import insights
from termstory.models import Project, Session


def _session(start, duration=0, project_id=None, commands=None, **kw):
    return Session(id=None, start_time=start, end_time=start + duration,
                   duration_seconds=duration, project_id=project_id,
                   commands=commands or [], **kw)


def test_time_distribution_sorted_by_duration():
    p = Project(id=1, name="Api", path="/srv/api", first_seen=0, last_seen=0,
                session_count=0, total_time=0)
    result = insights.calculate_time_distribution([_session(0, 25), _session(0, 75, 1)], [p])
    assert result == [("Api", 75.0, 75), ("General / No Project", 25.0, 25)]


def test_time_distribution_empty_when_no_time():
    assert insights.calculate_time_distribution([_session(0)], []) == []


def test_time_of_day_uses_session_midpoint():
    start = int(datetime(2026, 1, 5, 11, 30).timestamp())
    result = insights.calculate_time_of_day_distribution([_session(start, 7200)])
    assert result == {"morning": 0, "afternoon": 7200, "evening": 0}


def test_day_distribution_groups_by_weekday():
    monday = int(datetime(2026, 1, 5, 12, 0).timestamp())
    result = insights.calculate_day_distribution([_session(monday, 60), _session(monday, 30)])
    assert result["Monday"] == 90
    assert sum(result.values()) == 90
