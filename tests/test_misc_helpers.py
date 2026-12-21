"""Unit tests for small helpers in stats, timeline, predict and git_integration."""
from termstory import git_integration, predict, stats, timeline


def test_project_display_name_maps_missing_to_other():
    assert stats._project_display_name("") == "Other"
    assert stats._project_display_name("General / No Project") == "Other"
    assert stats._project_display_name("Api") == "Api"


def test_iso_from_ts_invalid_values():
    assert stats._iso_from_ts(None) is None
    assert stats._iso_from_ts(10 ** 20) is None


def test_make_bar_scales_and_handles_zero_max():
    assert timeline._make_bar(5, 10, width=4) == "██  "
    assert timeline._make_bar(0, 0, width=4) == "    "


def test_hour_bucket_boundaries():
    assert predict._hour_bucket(0) == "night"
    assert predict._hour_bucket(6) == "early-morning"
    assert predict._hour_bucket(23) == "late-night"
    assert predict._hour_bucket(24) == "unknown"


def test_clean_commit_message_keeps_hyphenated_identifiers():
    assert git_integration.clean_commit_message("fix: UTF-8 decoding (#12)") == "UTF-8 decoding"
    assert git_integration.clean_commit_message("SHA-1 support") == "SHA-1 support"
