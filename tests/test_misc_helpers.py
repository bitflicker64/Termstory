"""Unit tests for small helpers in stats, timeline, predict and git_integration."""
from termstory import git_integration, predict, stats, timeline


def test_project_display_name_maps_missing_to_other():
    assert stats._project_display_name("") == "Other"
    assert stats._project_display_name("General / No Project") == "Other"
    assert stats._project_display_name("Api") == "Api"
