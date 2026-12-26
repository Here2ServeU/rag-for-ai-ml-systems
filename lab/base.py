"""Shared helpers for the graders. They work on copies, so your own files are never changed."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(args, cwd, stdin="", seconds=180):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    try:
        return subprocess.run([sys.executable, *args], cwd=cwd, input=stdin, env=env, encoding="utf-8",
                              errors="replace", capture_output=True, timeout=seconds)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(args, 1, "", f"TimeoutError: it ran for {seconds} seconds and never finished")


def why(done):
    """The last line of an error, ready to add to a hint."""
    lines = [line for line in done.stderr.strip().splitlines() if line.strip()]
    return f" Python said: {lines[-1].strip()}" if done.returncode and lines else ""


@contextmanager
def throwaway(work):
    """A new folder with the course data and a copy of the learner's files."""
    folder = Path(tempfile.mkdtemp(prefix="t2s-"))
    try:
        for name in ("data", "lab"):
            if (ROOT / name).exists():
                shutil.copytree(ROOT / name, folder / name, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(work, folder / "my-work", ignore=shutil.ignore_patterns("__pycache__", "README.md"))
        yield folder
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def probe(folder, code, seconds=180):
    """Run a few lines next to the learner's files. The code prints one line of JSON. Returns (answer, done)."""
    start = "import json, sys\nsys.path[:0] = ['.', 'my-work']\n"
    done = run(["-c", start + code], folder, seconds=seconds)
    try:
        return json.loads(done.stdout.strip().splitlines()[-1]), done
    except (IndexError, ValueError):
        return None, done


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def installed(name):
    try:
        return version(name)
    except PackageNotFoundError:
        return None


def pins(path):
    """The name==version lines in a requirements file."""
    return dict(re.findall(r"^\s*([\w.-]+)\s*==\s*([\w.]+)", path.read_text(encoding="utf-8"), re.M))


def score(lessons, number, work):
    """None if the lesson isn't started. Otherwise a list of 3 (passed, hint) pairs."""
    *_, files, check = lessons[number]
    if not all((work / name).exists() for name in files):
        return None
    return check(work)


def folder_name(number):
    """The folder that belongs to a lesson: 1 -> lesson-01-..."""
    return next(ROOT.glob(f"lesson-{int(number):02d}-*")).name
