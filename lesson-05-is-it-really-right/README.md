# Lesson 5: Is It Really Right?

25 minutes · free and offline, on your own computer

> **Core idea:** Test the librarian and the reader apart.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Is a citation proof? *(No. Check that the page really says it.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

The answer is wrong. Did the librarian bring the wrong book, or did the reader misread it? You can't fix it
until you know.

**Your station:** the fifth one. You **grade the search and the answer**.

```text
open the book -> cut the cards -> find the card -> answer + show the page -> [GRADE BOTH]
```

**Three steps today:**

1. Score the search
2. Score the answer
3. Refresh the book

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Two Scores | 5 min |
| 2. A Small Golden Set | 4 min |
| 3. Keep It Fresh | 3 min |
| 4. Lab and checkpoint | 13 min |

---

## 1. Two Scores (5 min)

An answer is wrong. Before you fix anything, find out who made the mistake.

**Guess first:** the answer is wrong. Who made the mistake, the librarian or the reader?

<!-- run -->
```bash
python lesson-05-is-it-really-right/demo/two_scores.py
```

**You should see:**

```text
found the right page, misread it -> fix the reader: the prompt or the model
found the wrong page, read it well -> fix the search: cards, scores or k
found the right page, read it well -> nothing to fix
```

| Score | The question it answers | Its name |
|---|---|---|
| **Search score** | Was the right card in the top k? | **Recall at k** |
| **Answer score** | Does the answer match the card? | An answer that does is **faithful** |

If the search is bad, a better model won't help. If the reader is bad, more cards won't help.

## New words

| Word | Plain words |
|---|---|
| **Recall at k** | How often the right card is in the top results |
| **Faithful** | The answer matches the card |
| **Stale** | Out of date |

## 2. A Small Golden Set (4 min)

Open `data/golden.json`. It has 20 questions. Each one has the page we trust, and words the answer must include:

```text
{"q": "What does BK-310 cost?", "page": 5, "must": "$40"}
```

Three rules for a good golden set:

- **Use real questions**, in the words people really use.
- **Add a few hard ones**, like codes and odd wording.
- **When something fails in real life, add it.** Then it can't surprise you twice.

## 3. Keep It Fresh (3 min)

Books change. The search doesn't know that. If you add the new rule and forget to remove the old one, both are in there.

| When a page | You must |
|---|---|
| **Changes** | Replace all its cards |
| **Is deleted** | Delete all its cards |
| **Has an older twin** | Keep the newest date |

A card that's out of date is **stale**. It looks just as good as a fresh one.

---

## Break it, then fix it

Two vacation rules sit side by side. Which one wins?

<!-- run -->
```bash
python lesson-05-is-it-really-right/demo/old_rule.py
```

**You should see:**

```text
Staff get 12 days of vacation leave each year. (2023-02-01)
```

The old rule won, because its words fit the question better. It's three years out of date.

1. Open `lesson-05-is-it-really-right/demo/old_rule.py`. Change `KEEP_OLD = True` to `KEEP_OLD = False`. Save, and run it.
2. Now it says 18 days, from 2026.

Put `True` back when you're done.

## Lab (13 min)

**Your job:** Score your helper, change one thing, and score it again.

Copy the half-done file. It uses your three files from before.

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-05-is-it-really-right/practice/score_helper.py my-work/` | `Copy-Item lesson-05-is-it-really-right/practice/score_helper.py my-work/` |

Open `my-work/score_helper.py`, and fill the three gaps:

- [ ] **Gap 1:** did the search find the golden page?
- [ ] **Gap 2:** does the answer hold the words it must include?
- [ ] **Gap 3:** keep only the newest page for each title.

```bash
python my-work/score_helper.py
```

**You should see:** two scores before, two scores after, and which one improved. You changed **one** thing, the old rule. So you
know what made the difference.

**Look closer:** the search score didn't move. The right page was already in the top 3. The old page was just in there with it.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 5` | `make my-check LESSON=5` |

**You should see:**

```text
Lesson 5 - Is It Really Right?
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

Then run the finish line for the whole course:

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make ready` | `python course.py ready` |

Every line should say `[OK]`.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `No module named 'helper'` | Your file from the last lesson is missing | Finish Lesson 4 first, or run `python course.py catch-up 5` and copy the files |
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| `TypeError: 'in <string>' requires string` | You're searching inside a dictionary, not text | `answer( )` gives back a dictionary. Ask for its `"answer"` |
| "freshen should drop only the older cards" | A current rule was dropped too | Compare with the newest date **for that title**, not with one fixed date |

## Self-check

1. Search is good and answers are bad. Where do you look?
2. Why change only one thing at a time?

<details><summary>Answers</summary>

1. The prompt or the model.
2. So you know what made the difference.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Tell them about the two vacation rules. Then ask: "Whose mistake was it, the librarian's or the reader's?"

## Your win

**You built a helper you can trust more.** Next: AI Agents, or MLOps.

Bring your own project to the **[capstone](../docs/CAPSTONE.md)**.

---

📚 Part of **RAG for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
