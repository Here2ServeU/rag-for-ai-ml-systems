# Lesson 3: Search by Meaning

25 minutes · free and offline, on your own computer

> **Core idea:** Close in meaning, close on the map.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Why let cards overlap? *(So an idea is not cut in two.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You ask the librarian for "time off." The book says "vacation leave." A word search misses it. The librarian
knows they mean the same thing.

**Your station:** the third one. You **find the right card**.

```text
open the book -> cut the cards -> [FIND THE CARD] -> answer + show the page -> grade both
```

**Three steps today:**

1. Turn each card into numbers
2. Turn the question into numbers
3. Take the closest cards

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. A Map of Meaning | 5 min |
| 2. Search the Cards | 5 min |
| 3. Words and Meaning Together | 4 min |
| 4. Lab and checkpoint | 11 min |

---

## 1. A Map of Meaning (5 min)

An **embedding** turns text into numbers. Texts with close meanings get close numbers. Think of a map where words that belong
together live on the same street.

**Guess first:** which words will sit next to "time off"?

<!-- run -->
```bash
python lesson-03-search-by-meaning/demo/word_map.py
```

**You should see:**

```text
time off    vacation, holiday, leave
illness     sick, doctor
money back  refund, receipt
fixing      brake, chain
riding      helmet
```

"Vacation" and "holiday" look nothing alike. On this map, they're neighbors.

Our map has nine streets, and we typed them in by hand. Open `lab/embed.py` to see. A real embedding model learned its map
from huge amounts of text, with hundreds of directions or more.

## New words

| Word | Plain words |
|---|---|
| **Embedding** | Numbers that hold meaning |
| **Vector database** | Storage that finds close meanings |
| **Top-k** | How many cards you take |

One more, for later in this lesson: **Hybrid search**: search by word and by meaning.

## 2. Search the Cards (5 min)

You ask for "time off". The handbook says "vacation leave". A word search finds nothing. A meaning search does:

**Guess first:** how many cards hold the exact words "time off"?

<!-- run -->
```bash
python lesson-03-search-by-meaning/demo/top3.py
```

**You should see:**

```text
cards with the words 'time off': 0
  1.00  Vacation leave: 18 days
  0.00  Sick days: call before 8:00
  0.00  Returns: 30 days with a receipt
```

Read the scores: **1.00** points the same way, and **0.00** has nothing in common. Taking the best few is called **top-k**.
Here, k is 3.

| k | What happens |
|---|---|
| **1** | Cheap, but one bad pick and you have nothing |
| **3 to 5** | A good place to start |
| **50** | You pay for 50 cards, and the answer is buried |

A **vector database** does this same job for millions of cards, and does it fast.

## 3. Words and Meaning Together (4 min)

Meaning isn't enough for codes and names. `BK-310` has no meaning. It's just a label.

So use both. **Hybrid search** adds a word score to the meaning score:

| Question | Meaning helps | Words help |
|---|:-:|:-:|
| "How much time off do I get?" | Yes | No |
| "What does BK-310 cost?" | No | Yes |

One rule you can't skip: the cards and the question must use **the same embedding model**. Two models draw two different maps,
and a spot on one means nothing on the other.

---

## Break it, then fix it

Search for a code by meaning only:

<!-- run -->
```bash
python lesson-03-search-by-meaning/demo/codes.py
```

**You should see:**

```text
  0.00  Vacation leave: 18 days
  0.00  Repair prices: BK-204 chain $25, BK-310 brake $40
  0.00  Lost and found: 60 days
```

Every card scores zero. The search is blind here.

1. Open `lesson-03-search-by-meaning/demo/codes.py`. Change `USE_WORDS = False` to `USE_WORDS = True`. Save, and run it.
2. The repair card jumps to 1.00.

Put `False` back when you're done.

## Lab (11 min)

**Your job:** Build a small local search over your cards.

Copy the half-done file. It uses your `my-work/cut_cards.py` from Lesson 2.

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-03-search-by-meaning/practice/search.py my-work/` | `Copy-Item lesson-03-search-by-meaning/practice/search.py my-work/` |

Open `my-work/search.py`, and fill the three gaps:

- [ ] **Gap 1:** embed the question, and embed the card's title with its text.
- [ ] **Gap 2:** add the two scores.
- [ ] **Gap 3:** return only the best k.

```bash
python my-work/search.py
```

**You should see:** Vacation leave at the top for "time off", and Repair prices at the top for the code.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 3` | `make my-check LESSON=3` |

**You should see:**

```text
Lesson 3 - Search by Meaning
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker runs 20 test questions from `data/golden.json`. The right page must be in the top 3 for at least 90% of them.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `No module named 'cut_cards'` | Your file from the last lesson is missing | Finish Lesson 2 first, or run `python course.py catch-up 3` and copy the file |
| `NameError: name '____' is not defined` | Python met a gap you haven't filled | Search the file for `____` |
| "product codes must work" | You're only using one of the two scores | You need both scores in gap 2 |
| "Return exactly k cards" | The number of cards is fixed | `scored[:k]` keeps the first k. Don't type a 3 |

## Self-check

1. Why not take 50 cards?
2. What must match between cards and questions?

<details><summary>Answers</summary>

1. It costs more and buries the answer.
2. The same embedding model.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Play librarian. They ask for something in odd words, and you say which "street" it lives on.

## Your win

**You can find the page.** Next: answer from it and show it.

Go to **[Lesson 4: Answer With a Source](../lesson-04-answer-with-a-source/README.md)**.

---

📚 Part of **RAG for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
