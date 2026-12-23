"""Every command marked `<!-- run -->` in a lesson really prints what the lesson says."""
import re
import shlex

import pytest

from lab.base import ROOT, run

LESSONS = sorted(ROOT.glob("stage-*/lesson-*/README.md"))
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
