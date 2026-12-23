"""Test the graders: full marks for the samples, and not for unfinished or wrong work."""
import shutil

import pytest

import course
from lab.base import ROOT, installed, pins, score
from lab.checks import LESSONS
from tests.wrong_answers import WRONG


def points(result):
    return [bool(passed) for passed, _ in result]


def test_the_box_matches_the_recipe_card():
    wrong = {n: installed(n) for n, v in pins(ROOT / "requirements.txt").items() if installed(n) != v}
    assert not wrong, f"run: python -m pip install -r requirements.txt ({wrong})"


@pytest.mark.parametrize("lesson", list(LESSONS))
def test_samples_get_full_marks(desk, lesson):
    result = score(LESSONS, lesson, desk)
    assert points(result) == [True] * 3, result


@pytest.mark.parametrize("lesson", list(LESSONS))
def test_a_blank_desk_is_not_started(tmp_path, lesson):
    assert score(LESSONS, lesson, tmp_path) is None


@pytest.mark.parametrize("lesson", list(LESSONS))
def test_untouched_starters_do_not_pass(desk, lesson):
    a, b = lesson.split(".")
    practice = ROOT / f"stage-{a}/lesson-{a}-{b}/practice"
    shutil.copytree(practice, desk, dirs_exist_ok=True)
    assert not all(points(score(LESSONS, lesson, desk)))


@pytest.mark.parametrize("lesson, name, old, new, wanted", WRONG)
def test_wrong_answers_are_caught(desk, lesson, name, old, new, wanted):
    text = (desk / name).read_text(encoding="utf-8")
    assert old in text, old
    (desk / name).write_text(text.replace(old, new), encoding="utf-8")
    result = score(LESSONS, lesson, desk)
    assert points(result) == wanted, result


def test_ready(desk, capsys):
    course.ready(desk)
    assert "GREEN" in capsys.readouterr().out
    (desk / list(LESSONS.values())[-1][2][0]).unlink()
    with pytest.raises(SystemExit):
        course.ready(desk)
