# RAG for AI/ML Systems

**By the end, you build a helper that finds the right page in your own documents, answers from it, shows its source, and says "I don't know" when the answer is not there.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up. No AI account and no API key.

## Start here

You need no IT experience. Never opened a terminal? START-HERE shows you how.

1. **Watch the setup video for your computer.** Only that one. Pause when you need to, and type along.
   - Mac: [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) <!-- TODO: swap in Emmanuel's own T2S Mac video -->
   - Windows: [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) <!-- TODO: swap in Emmanuel's own T2S Windows video -->
2. Follow **[START-HERE.md](START-HERE.md)**. You'll meet the terminal, and download the course.
3. Open **[Lesson 1](lesson-01-closed-book-open-book/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The promise

> By the end, you build a helper that finds the right page in your own documents, answers from it, shows its source, and says "I don't know" when the answer is not there.

## The one picture

**An open-book test. The librarian finds the page, and the model reads it to you.**

| At an open-book test | In your helper | Lesson |
|---|---|:-:|
| You may open the book | The model reads your page before it answers | 1 |
| The book is cut into cards | Chunks, each with a label | 2 |
| The librarian finds the page | Search by meaning and by word | 3 |
| You answer, and point to the page | An answer with a source, or "I don't know" | 4 |
| The teacher grades both of you | One score for the search, one for the answer | 5 |

## The journey: 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| 1 | [Closed Book, Open Book](lesson-01-closed-book-open-book/README.md) | *Don't make it remember. Let it look.* | `pages.json` | 20 min |
| 2 | [Cut the Book Into Cards](lesson-02-cut-the-book-into-cards/README.md) | *Too big is noise. Too small is nonsense.* | `cut_cards.py` | 25 min |
| 3 | [Search by Meaning](lesson-03-search-by-meaning/README.md) | *Close in meaning, close on the map.* | `search.py` | 25 min |
| 4 | [Answer With a Source](lesson-04-answer-with-a-source/README.md) | *No page, no answer.* | `helper.py` | 25 min |
| 5 | [Is It Really Right?](lesson-05-is-it-really-right/README.md) | *Test the librarian and the reader apart.* | `score_helper.py` | 25 min |

**20 + 25 + 25 + 25 + 25 = 120 minutes.** Setup and the Terminal Bridge are outside the clock.
Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## What this course is, and isn't

This course teaches how RAG works, step by step, with code you can read.

**Not yet:** running a vector database, picking a commercial embedding model, reranking, graph RAG and building a web app.

## What you'll be able to do

- Answer from the right page, and show it
- Cut a document into labeled cards
- Find the right card by meaning and by word
- Answer with a source, or say I don't know
- Score the search and the answer apart

## Check your work

| Command | Shortcut, if you have `make` | What it tells you |
|---|---|---|
| `python course.py check` | `make check` | Does the course work on this computer? |
| `python course.py my-check` | `make my-check` | A score for your own work, with hints |
| `python course.py ready` | `make ready` | Have you finished every lab? |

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
| 4 | [Cloud for AI/ML Systems](https://github.com/Here2ServeU/cloud-for-ai-ml-systems) | Foundation |
| 5 | [Kubernetes for AI/ML Systems](https://github.com/Here2ServeU/kubernetes-for-ai-ml-systems) | Specialty |
| 6 | [LLMs for AI/ML Systems](https://github.com/Here2ServeU/llms-for-ai-ml-systems) | Specialty |
| **7** | **RAG for AI/ML Systems** | **You are here** |
| 8 | [ML and GPUs for AI/ML Systems](https://github.com/Here2ServeU/ml-and-gpus-for-ai-ml-systems) | Specialty |
| 9 | [MLOps for AI/ML Systems](https://github.com/Here2ServeU/mlops-for-ai-ml-systems) | Specialty |
| 10 | [AI Agents for AI/ML Systems](https://github.com/Here2ServeU/ai-agents-for-ai-ml-systems) | Specialty |

It leads to **Zero to AI Ch 17 (the Library)**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
