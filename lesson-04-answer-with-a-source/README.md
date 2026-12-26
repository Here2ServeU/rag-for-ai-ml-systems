# Lesson 4: Answer With a Source

25 minutes · free and offline, on your own computer

> **Core idea:** No page, no answer.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What must match between cards and questions? *(The same embedding model.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A good shop worker does not guess. They say, "It is on page 12. Let me show you." And if it is not in the
book, they say so.

**Your station:** the fourth one. You **answer, and show the page**.

```text
open the book -> cut the cards -> find the card -> [ANSWER + SHOW THE PAGE] -> grade both
```

**Three steps today:**

1. Give it only the cards you found
2. Ask for the source with each claim
3. Let it say "I don't know."

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. The Answer Prompt | 4 min |
| 2. Show the Page | 4 min |
| 3. Who May Read This? | 4 min |
| 4. Lab and checkpoint | 13 min |

---

## 1. The Answer Prompt (4 min)

Now the model gets three things, in this order: the rules, the cards you found, then the question.

**Guess first:** what should the model read first, the rules or the question?

<!-- run -->
```bash
python lesson-04-answer-with-a-source/demo/answer_prompt.py
```

**You should see:**

```text
Answer only from the cards below.
Name the page for each claim.
If the cards don't say, answer: I don't know.

[page 4] A customer can return a bike within 30 days and get a full refund.

Question: How long does a customer have to return a bike?
```

Look at the first rule: **only from the cards**. Without it, the model may mix in things it half remembers.

And look at the last rule. If you never allow "I don't know", you'll always get an answer, even when there isn't one.

## New words

| Word | Plain words |
|---|---|
| **Citation** | Where the answer came from |
| **Refusal** | Saying the answer is not there |
| **Access rule** | Who may read which card |

## 2. Show the Page (4 min)

A **citation** says where the answer came from. It lets a person check in ten seconds. But a citation is a promise, not proof:

**Guess first:** two claims point to page 4. Are both really there?

<!-- run -->
```bash
python lesson-04-answer-with-a-source/demo/check_source.py
```

**You should see:**

```text
'within 30 days' on page 4? yes
'within 90 days' on page 4? NO, check this answer
```

The second claim names a real page. The page just doesn't say it. So check two things:

1. Is the page real, and was it one of the cards you sent?
2. Do the words really appear there?

## 3. Who May Read This? (4 min)

Page 8 is for managers. What if a new helper asks about it?

**Guess first:** will the new helper see page 8?

<!-- run -->
```bash
python lesson-04-answer-with-a-source/demo/who_may_read.py
```

**You should see:**

```text
cards the model sees: 1
it says: You get a 20 percent discount on parts and clothes.
```

The model never saw the managers' card, so it can't repeat it. That's the only safe way.

"Please don't mention pay" in the prompt is **not** a lock. Someone will find the right words to get around it. Change `FILTER`
to `False` and run it again to see what leaks. Then put `True` back.

---

## Break it, then fix it

Your helper will have a **bar**. If no card scores high enough, it says "I don't know."

After the lab, try this in `my-work/helper.py`:

1. Change `BAR = 0.6` to `BAR = 0`. Save, and run it.
2. Look at the wifi question. The handbook says nothing about wifi, and now the helper answers anyway, with a page number and all.
3. Put `0.6` back. "I don't know" is the right answer again.

A wrong answer with a source looks even more real than one without.

## Lab (13 min)

**Your job:** Build the full helper: question, search, answer, and source.

Copy the half-done file. It uses your `cut_cards.py` and `search.py`.

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-04-answer-with-a-source/practice/helper.py my-work/` | `Copy-Item lesson-04-answer-with-a-source/practice/helper.py my-work/` |

Open `my-work/helper.py`, and fill the three gaps:

- [ ] **Gap 1:** which cards may this user read?
- [ ] **Gap 2:** which cards reach the bar?
- [ ] **Gap 3:** which page did the answer come from?

```bash
python my-work/helper.py
```

**You should see:** two answers with a page, and two that say "I don't know". The pay raise question gets "I don't know"
because you asked as a regular user.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 4` | `make my-check LESSON=4` |

**You should see:**

```text
Lesson 4 - Answer With a Source
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker asks 17 questions, two trick questions, and the pay question as two different users.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `No module named 'search'` | Your file from the last lesson is missing | Finish Lesson 3 first, or run `python course.py catch-up 4` and copy the files |
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| It answers the wifi question | A weak match counts as an answer | Compare the card's score with `BAR` in gap 2 |
| Managers can't see page 8 | The rule blocks everyone | Managers read every card. Use `or` in gap 1 |

## Self-check

1. Why filter before the model reads?
2. Is a citation proof?

<details><summary>Answers</summary>

1. A model can repeat anything it was shown.
2. No. Check that the page really says it.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Ask them three questions about a book on the table. One of them shouldn't be in the book. What did they do?

## Your win

**Your helper shows its work.** Next: find out how good it is.

Go to **[Lesson 5: Is It Really Right?](../lesson-05-is-it-really-right/README.md)**.

---

📚 Part of **RAG for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
