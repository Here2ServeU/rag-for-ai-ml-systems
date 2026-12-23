# RAG for AI/ML Systems

**By the end, you build a helper that finds the right page in your own documents, answers from it, shows its source, and says "I don't know" when the answer is not there.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up. No AI account and no API key.

## Start here

1. **Watch one setup video.** It installs Git, Python and VS Code: **[Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0)** · **[Windows](https://www.youtube.com/watch?v=f091sbQSv7I)**
2. Follow **[START-HERE.md](START-HERE.md)** to download the course and build your box.
3. Open **[Lesson 1.1](stage-1/lesson-1-1/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The one picture

**An open-book test. The librarian finds the page, and the model reads it to you.**

| At an open-book test | In your helper | Lesson |
|---|---|:-:|
| You may open the book | The model reads your page before it answers | 1.1 |
| The book is cut into cards | Chunks, each with a label | 1.2 |
| The librarian finds the page | Search by meaning and by word | 2.1 |
| You answer, and point to the page | An answer with a source, or "I don't know" | 2.2 |
| The teacher grades both of you | One score for the search, one for the answer | 3.1 |

## The journey: 3 stages, 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| | **Stage 1: Give It the Book** | | | **45 min** |
| 1.1 | [Closed Book, Open Book](stage-1/lesson-1-1/README.md) | *Don't make it remember. Let it look.* | `pages.json` | 20 min |
| 1.2 | [Cut the Book Into Cards](stage-1/lesson-1-2/README.md) | *Too big is noise. Too small is nonsense.* | `cut_cards.py` | 25 min |
| | **Stage 2: Find the Right Page** | | | **50 min** |
| 2.1 | [Search by Meaning](stage-2/lesson-2-1/README.md) | *Close in meaning, close on the map.* | `search.py` | 25 min |
| 2.2 | [Answer With a Source](stage-2/lesson-2-2/README.md) | *No page, no answer.* | `helper.py` | 25 min |
| | **Stage 3: Test It & make ready** | | | **25 min** |
| 3.1 | [Is It Really Right?](stage-3/lesson-3-1/README.md) | *Test the librarian and the reader apart.* | `score_helper.py` | 25 min |

Setup time is separate. Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## Check your work

| Command | Windows, or no `make` | What it tells you |
|---|---|---|
| `make check` | `python course.py check` | Does the course work on this computer? |
| `make my-check` | `python course.py my-check` | A score for your own work, with hints |
| `make ready` | `python course.py ready` | Have you finished every lab? |

You save your files in [my-work/](my-work/README.md). Try each lab before you open [solutions/](solutions/README.md).

**What's real, and what's practice.** The handbook is made up. The search math is real. The embedding and the reader are tiny
stand-ins, so every lab is free and gives the same result each time. In a real project you swap in a real embedding model, a
vector database and an LLM. The steps stay the same.

## Learn together

It's more fun with someone beside you. See [LEARN-TOGETHER.md](LEARN-TOGETHER.md).

## Where this course fits

This is **course 7 of 12**. It's the third specialty. Take LLMs for AI/ML Systems first.

| # | Course | |
|:-:|---|---|
| 1 | [Linux for AI/ML Systems](https://github.com/Here2ServeU/linux-for-ai-ml-systems) | Foundation |
| 2 | [Python for AI/ML Systems](https://github.com/Here2ServeU/python-for-ai-ml-systems) | Foundation |
| 3 | [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems) | Foundation |
| 4 | Cloud for AI/ML Systems | Foundation |
| 5 | Kubernetes for AI/ML Systems | Specialty |
| 6 | LLMs for AI/ML Systems | Specialty |
| **7** | **RAG for AI/ML Systems** | **You are here** |
| 8 | ML and GPUs for AI/ML Systems | Specialty |
| 9 | MLOps for AI/ML Systems | Specialty |
| 10 | AI Agents for AI/ML Systems | Specialty |

It leads to **Zero to AI Ch 17 (the Library)**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
