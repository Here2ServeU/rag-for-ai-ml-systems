# Lesson 2: Cut the Book Into Cards

25 minutes · free and offline, on your own computer

> **Core idea:** Too big is noise. Too small is nonsense.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Does RAG change the model itself? *(No. It changes what the model reads.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You copy a recipe onto cards. If one card holds the whole book, you can't find anything. If each card holds
three words, you can't cook.

**Your station:** the second one. You **cut the book into cards**.

```text
open the book -> [CUT THE CARDS] -> find the card -> answer + show the page -> grade both
```

**Three steps today:**

1. Clean the text
2. Cut it into cards
3. Label each card with its source

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Clean First | 4 min |
| 2. Pick a Size | 5 min |
| 3. Label Every Card | 4 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. Clean First (4 min)

Every page of the handbook has the same menu and the same footer. If you keep them, all your cards look alike, and the search
gets confused. So clean first.

**Guess first:** what repeats on every page?

<!-- run -->
```bash
python lesson-02-cut-the-book-into-cards/demo/clean.py
```

**You should see:**

```text
85 lines before, 56 after
removed: ['Home | Rules | Contact', 'Blue Kite Bikes - staff handbook']
```

It counts each line. A line that shows up on all ten pages is junk.

**Guess first, next time:** what repeats on the pages you use every day?

## New words

| Word | Plain words |
|---|---|
| **Chunk** | One card of text |
| **Overlap** | A few lines shared by two cards |
| **Metadata** | Labels such as title, page, and date |

## 2. Pick a Size (5 min)

A **chunk** is one card of text. How big should it be? Try one page, cut three ways:

**Guess first:** which size gives a card that makes sense alone?

<!-- run -->
```bash
python lesson-02-cut-the-book-into-cards/demo/sizes.py
```

**You should see:**

```text
size 3: 9 cards. The first one: 'Ask your manager'
size 12: 3 cards. The first one: 'Ask your manager two weeks before you go. You can carry 5'
size 100: 1 cards. The first one: 'Ask your manager two weeks before you go. You can carry 5 unused days into the next year. Leave in December fills up first, so ask early.'
```

| Size | What goes wrong, or right |
|---|---|
| **Too small** (3 words) | "Ask your manager" about what? The card makes no sense alone |
| **Too big** (the whole book) | The answer is in there somewhere, with everything else |
| **About right** | One card holds one idea |

There's no perfect number. Start with a few sentences, then test. You'll score it in Lesson 5.

**Overlap** means the next card starts with the last line of the card before it. An idea that sits on the cut is safe in both.

## 3. Label Every Card (4 min)

A card with no label is a page torn from a book. You can't tell where it came from. Give every card **metadata**:

```text
{"id": "p8-1", "title": "Pay raises", "page": 8, "date": "2026-04-01", "who": "managers", "text": "..."}
```

| Label | What it's for |
|---|---|
| **title, page** | Showing the source |
| **date** | Picking the newest rule when two disagree |
| **who** | Keeping private pages private |

You'll use every one of these before the course ends.

---

## Break it, then fix it

A table is one idea. Cut it in half, and see what happens:

<!-- run -->
```bash
python lesson-02-cut-the-book-into-cards/demo/half_table.py
```

**You should see:**

```text
the reader picked: | Code | Repair | Price |
```

You asked about **BK-310**. It showed you BK-204, with the wrong price. The right row landed on another card.

1. Open `lesson-02-cut-the-book-into-cards/demo/half_table.py`. Change `KEEP_WHOLE = False` to `KEEP_WHOLE = True`. Save, and run it.
2. Now the reader picks the BK-310 row, at $40.

Put `False` back when you're done.

## Lab (12 min)

**Your job:** Turn the practice handbook into labeled cards.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-02-cut-the-book-into-cards/practice/cut_cards.py my-work/` | `Copy-Item lesson-02-cut-the-book-into-cards/practice/cut_cards.py my-work/` |

Open `my-work/cut_cards.py`, and fill the gaps:

- [ ] **Gap 1:** skip the junk lines.
- [ ] **Gap 2:** start each new card with the last line of the one before.
- [ ] **Gap 3:** three labels: the page as a number, the date and who may read it.

```bash
python my-work/cut_cards.py
```

**You should see:** how many cards you made, then the labels of the first three.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 2` | `make my-check LESSON=2` |

**You should see:**

```text
Lesson 2 - Cut the Book Into Cards
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| `AttributeError: 'NoneType' object has no attribute 'groups'` | The search for the date found nothing | The menu line is still there, so the date isn't on the second line. Check gap 1 |
| "Each new card should start with the last line" | The new card starts from zero | `now[-1]` is the last item in a list |
| "its page as a number" | The label is text, not a number | `number` is text. `int( )` turns it into a number |

## Self-check

1. Why let cards overlap?
2. Why save the date?

<details><summary>Answers</summary>

1. So an idea is not cut in two.
2. So you can prefer the newest rule.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Cut a real page of text into cards with scissors or a pen. Where was it hard to cut?

## Your win

**Your cards are ready.** Next: find one by meaning.

Go to **[Lesson 3: Search by Meaning](../lesson-03-search-by-meaning/README.md)**.

---

📚 Part of **RAG for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
