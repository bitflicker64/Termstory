"""Unit tests for the path and command helpers in termstory.project."""
from termstory import project
from termstory.models import Project


def test_extract_cd_path_skips_flags():
    assert project.extract_cd_path("cd -P /srv/app") == "/srv/app"


def test_extract_cd_path_previous_directory():
    assert project.extract_cd_path("cd -") == "-"


def test_extract_cd_path_unclosed_quote_falls_back():
    assert project.extract_cd_path("cd 'broken") == "'broken"


def test_humanize_project_name_only_prefixes():
    assert project.humanize_project_name("/work/my-project") == "My-project"


def test_humanize_project_name_expands_abbreviations():
    assert project.humanize_project_name("/work/k8s_db-cli/") == "Kubernetes Database CLI"
