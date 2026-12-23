# Course map

**Course 7 of 12** · 120 minutes · 3 stages, 5 lessons, in sections of 3 to 5 minutes, plus a lab

## The one picture

An open-book test. The librarian finds the page, and the model reads it to you.

## Stage 1: Give It the Book (45 min)

**Goal:** See why AI guesses, and get your documents ready.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[1.1 Closed Book, Open Book](stage-1/lesson-1-1/README.md)** | The Confident Wrong Answer | 4 min | Ask about a made-up company rule and see a guess. |
|  | Find, Then Answer | 4 min | The three steps on one drawing. |
|  | RAG, Fine-Tuning, or a Longer Prompt? | 4 min | When each one fits. |
|  | Lab and checkpoint | 8 min | Answer five questions by hand-picking the right page. |
| **[1.2 Cut the Book Into Cards](stage-1/lesson-1-2/README.md)** | Clean First | 4 min | Remove menus, repeated footers, and blank lines. |
|  | Pick a Size | 5 min | Compare small, medium, and large cards. |
|  | Label Every Card | 4 min | Title, page, date, and who may read it. |
|  | Lab and checkpoint | 12 min | Turn the practice handbook into labeled cards. |

## Stage 2: Find the Right Page (50 min)

**Goal:** Search by meaning, then answer with a source.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[2.1 Search by Meaning](stage-2/lesson-2-1/README.md)** | A Map of Meaning | 5 min | Put ten words on a map and see which sit together. |
|  | Search the Cards | 5 min | Take the top 3 and read their scores. |
|  | Words and Meaning Together | 4 min | Codes and names often need an exact word search. |
|  | Lab and checkpoint | 11 min | Build a small local search over your cards. |
| **[2.2 Answer With a Source](stage-2/lesson-2-2/README.md)** | The Answer Prompt | 4 min | Rules, cards, and then the question. |
|  | Show the Page | 4 min | Add a source to each claim, then check it. |
|  | Who May Read This? | 4 min | Filter cards by user before the model sees them. |
|  | Lab and checkpoint | 13 min | Build the full helper: question, search, answer, and source. |

## Stage 3: Test It & make ready (25 min)

**Goal:** Score the search and the answer apart, and keep the book fresh.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[3.1 Is It Really Right?](stage-3/lesson-3-1/README.md)** | Two Scores | 5 min | Search score and answer score. |
|  | A Small Golden Set | 4 min | 20 questions with known pages. |
|  | Keep It Fresh | 3 min | Update, replace, and delete old cards. |
|  | Lab and checkpoint | 13 min | Score your helper, change one thing, and score it again. |

## The promise, and what proves it

> By the end, you build a helper that finds the right page in your own documents, answers from it, shows its source, and says "I don't know" when the answer is not there.

`make ready` runs one check for each lesson.

| Lesson | You can | What proves it |
|:-:|---|---|
| 1.1 | Answer from the right page, and show it | All five answers point to a page, and make check passes. |
| 1.2 | Cut a document into labeled cards | No card is empty, each has a source, and make my-check passes. |
| 2.1 | Find the right card by meaning and by word | The right card is in the top 3 for most test questions, and make check passes the target. |
| 2.2 | Answer with a source, or say I don't know | Answers show sources, two trick questions are refused, and make check passes. |
| 3.1 | Score the search and the answer apart | You can say which part improved, and make ready is green. |

In this repo, `make my-check` scores your own work, and `make check` tests the course itself.

## Where it leads

Zero to AI Ch 17 (the Library)
