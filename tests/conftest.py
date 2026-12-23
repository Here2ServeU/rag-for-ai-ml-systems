import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lab.base import ROOT  # noqa: E402
from lab.checks import LESSONS  # noqa: E402


@pytest.fixture
def desk(tmp_path):
    """A pretend my-work folder that holds every sample answer."""
    work = tmp_path / "my-work"
    work.mkdir()
    for number in LESSONS:
        shutil.copytree(ROOT / "solutions" / f"lesson-{number.replace('.', '-')}", work, dirs_exist_ok=True)
    return work


@pytest.fixture(scope="session")
def course_copy(tmp_path_factory):
    """A throwaway copy of the course, so a check never touches the learner's files."""
    folder = tmp_path_factory.mktemp("course") / "copy"
    shutil.copytree(ROOT, folder, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", "my-work", "catch-up"))
    (folder / "my-work").mkdir()
    return folder
