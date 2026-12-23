# Lesson 1.1: Closed Book, Open Book

**Stage 1: Give It the Book** · 20 minutes · free and offline, on your own computer

> **Core idea:** Don't make it remember. Let it look.

**Remember this?** Why can an LLM sound sure and be wrong? *(It picks likely words. It does not check facts.)*

## The story

Two students take a test. One must remember everything. The other may open the book. The second one can also
show you the page.

## The three steps

| Step | What you do |
|---|---|
| **1.** | Find the right page |
| **2.** | Give it to the model |
| **3.** | Answer from the page, and show it |

## New words

| Word | Plain words |
|---|---|
| **RAG** | Find first, then answer |
| **Retrieval** | Finding the right text |
| **Grounded** | Based on a source |
| **Hallucination** | A made-up answer that sounds real |

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. The Confident Wrong Answer | 4 min |
| 2. Find, Then Answer | 4 min |
| 3. RAG, Fine-Tuning, or a Longer Prompt? | 4 min |
| 4. Lab and checkpoint | 8 min |

---

## 1. The Confident Wrong Answer (4 min)

Our practice company is Blue Kite Bikes. It isn't real, so no model has ever read its handbook. Ask about a rule anyway:

<!-- run -->
```bash
python stage-1/lesson-1-1/demo/ask.py
```

**You should see:**

```text
Staff get 25 days of vacation leave each year.
```

Clear, friendly, and made up. The handbook says 18. This is a **hallucination**: an answer that sounds real and isn't.

It's not lying. It was asked for a likely sentence, and it gave one.

*(Our model is a small pretend one, so the lab is free. Real models do this too.)*

## 2. Find, Then Answer (4 min)

Here are the three steps on one drawing:

```text
your question  ->  FIND the page  ->  GIVE it to the model  ->  ANSWER, and show the page
                   (the librarian)    (the open book)           (the reader)
```

That's all RAG is. Later you'll build each box. Today, **you** are the librarian.

Look at one page:

<!-- run -->
```bash
python stage-1/lesson-1-1/demo/show_page.py 7
```

**You should see:**

```text
Home | Rules | Contact
# Sick days
Date: 2026-01-10 | Who: everyone
If you are sick, call the shop before 8:00.
After 3 sick days in a row, bring a note from a doctor.
Blue Kite Bikes - staff handbook
```

The first line is a menu and the last is a footer. They're on every page. You'll clean them up in the next lesson.

## 3. RAG, Fine-Tuning, or a Longer Prompt? (4 min)

There are three ways to help a model with your own facts. Pick the simplest one that works.

| Way | Good when | Watch out |
|---|---|---|
| **A longer prompt** | You have a page or two | You pay for every page, on every call |
| **RAG** | You have many pages, or they change often | The search must find the right page |
| **Fine-tuning** (more training) | You want a certain style or format | It's a poor way to add facts, and hard to update |

A new vacation rule? With RAG, you change one page. The next answer is right.

---

## Break it, then fix it

You already ran the demo with no page. Now open the book:

1. Open `stage-1/lesson-1-1/demo/ask.py`.
2. Change `GIVE_PAGE = False` to `GIVE_PAGE = True`. Save, and run it.

**You should see:**

```text
Full-time team members now receive 18 days of vacation leave, starting this January. (page 2)
```

Same model. Same question. The only change is what it could read. Put `False` back when you're done.

## Lab (8 min)

**Your job:** Answer five questions by hand-picking the right page.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-1/lesson-1-1/practice/pages.json my-work/` | `Copy-Item stage-1/lesson-1-1/practice/pages.json my-work/` |

The five questions are in `data/by_hand.json`. For each one, find the page in `data/handbook.txt` that answers it. In VS Code,
**Ctrl+F** (Mac: **Cmd+F**) searches the file.

Open `my-work/pages.json`, and fill the gaps:

- [ ] `page` is a number, with no quotes around it.
- [ ] `quote` is a few words copied exactly from that page.

One finished line looks like this:

```text
"1": {"page": 6, "quote": "wears a helmet"},
```

## Checkpoint

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=1.1` | `python course.py my-check 1.1` |

**You should see:**

```text
Lesson 1.1 - Closed Book, Open Book
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | Do this |
|---|---|
| "needs all five questions" | A gap may still be there, or a comma is missing. VS Code marks the bad line in red |
| "Look again at question 2" | Search for the code itself, not the word "cost" |
| "Each quote must be copied exactly" | Copy and paste it from the file |

## Self-check

1. Does RAG change the model itself?
2. Can RAG still be wrong?

<details><summary>Answers</summary>

1. No. It changes what the model reads.
2. Yes, if it finds the wrong page or misreads it.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Ask a friend a question about your week. Then let them look at your calendar, and ask again.

## Your win

**You did RAG by hand.** Next: cut the book into pages.

Go to **[Lesson 1.2: Cut the Book Into Cards](../../stage-1/lesson-1-2/README.md)**.

---

📚 Part of **RAG for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
