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


def test_disambiguate_leaves_unique_names_alone():
    p = Project(id=1, name="Api", path="/srv/api", first_seen=0, last_seen=0,
                session_count=0, total_time=0)
    assert project.disambiguate_project_names([p]) == {1: "Api"}


def test_disambiguate_skips_projects_without_id():
    p = Project(id=None, name="Api", path="/srv/api", first_seen=0, last_seen=0,
                session_count=0, total_time=0)
    assert project.disambiguate_project_names([p]) == {}


def test_project_indicative_build_commands():
    assert project._is_project_indicative_command("cargo build") is True
    assert project._is_project_indicative_command("  git commit -m x") is True


def test_project_indicative_ignores_read_only_commands():
    assert project._is_project_indicative_command("git status") is False
    assert project._is_project_indicative_command("ls -la") is False


def test_extract_file_args_skips_flags_and_plain_words():
    assert project._extract_file_args("vim -n src/app.py notes") == ["src/app.py"]


def test_extract_file_args_skips_urls_and_assignments():
    cmd = "curl https://example.com/a.txt OUT=b.txt $HOME/c.txt"
    assert project._extract_file_args(cmd) == []


def test_split_chained_commands_respects_quotes():
    assert project.split_chained_commands("echo 'a && b' ; ls") == ["echo 'a && b'", "ls"]


def test_split_chained_commands_keeps_single_pipe():
    assert project.split_chained_commands("cat a | wc -l || true") == ["cat a | wc -l", "true"]
