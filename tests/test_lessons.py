"""Every command marked `<!-- run -->` in a lesson really prints what the lesson says."""
import re
import shlex

import pytest

from lab.base import ROOT, folder_name, run
from lab.checks import LESSONS as COURSE

LESSONS = sorted(ROOT.glob("lesson-*/README.md"))
MARKED = re.compile(r"<!-- run -->\n```bash\n(.+?)\n```.*?```text\n(.*?)```", re.S)


def examples():
    for lesson in LESSONS:
        for command, wanted in MARKED.findall(lesson.read_text(encoding="utf-8")):
            yield pytest.param(command, wanted, id=f"{lesson.parent.name}: {command}")


@pytest.mark.parametrize("command, wanted", list(examples()))
def test_you_should_see(course_copy, command, wanted):
    program, *args = shlex.split(command)
    assert program == "python"
    done = run(args, course_copy)
    assert done.returncode == 0, done.stderr
    assert done.stdout.replace("\r\n", "\n").strip() == wanted.strip()


def test_links_between_pages_work():
    broken = []
    for page in ROOT.rglob("*.md"):
        if {".venv", "my-work", "catch-up"} & set(page.relative_to(ROOT).parts[:-1]) - {"my-work"}:
            continue
        for link in re.findall(r"\]\(([^)#\s]+)", page.read_text(encoding="utf-8")):
            if not link.startswith(("http", "mailto")) and not (page.parent / link).exists():
                broken.append(f"{page.relative_to(ROOT)} -> {link}")
    assert not broken


def test_folders_and_checkpoints_match_the_graders():
    assert [page.parent.name for page in LESSONS] == [folder_name(number) for number in COURSE]
    for number, (title, *_) in COURSE.items():
        text = (ROOT / folder_name(number) / "README.md").read_text(encoding="utf-8")
        assert text.startswith(f"# Lesson {number}: {title}\n")
        assert f"Lesson {number} - {title}\n  Score: 3 / 3" in text
        assert f"python course.py my-check {number}" in text


def test_section_times_add_up():
    total = 0
    for lesson in LESSONS:
        text = lesson.read_text(encoding="utf-8")
        promised = int(re.search(r"## Your (\d+) minutes", text).group(1))
        assert sum(map(int, re.findall(r"^\| \d\. .+ \| (\d+) min \|$", text, re.M))) == promised, lesson
        total += promised
    assert total == 120


def test_no_old_names_left():
    old = re.compile(r"stage-[123]\b|lesson-[123]-[12]\b|\b[Ll]essons? [1-3]\.[1-3]\b|LESSON=\d\.|(?:my-check|catch-up) \d\.")
    for page in ROOT.rglob("*"):
        parts = set(page.relative_to(ROOT).parts)
        if {".venv", ".git", "catch-up", "my-work", "data"} & parts or page.name in ("CHANGELOG.md", "test_lessons.py"):
            continue
        if page.is_file() and page.suffix in {".md", ".py", ".sh", ".yml", ".yaml", ""}:
            assert not old.search(page.read_text(encoding="utf-8", errors="ignore")), page.relative_to(ROOT)
