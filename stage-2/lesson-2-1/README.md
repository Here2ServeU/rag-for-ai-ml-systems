# Lesson 2.1: Search by Meaning

**Stage 2: Find the Right Page** · 25 minutes · free and offline, on your own computer

> **Core idea:** Close in meaning, close on the map.

**Remember this?** Why let cards overlap? *(So an idea is not cut in two.)*

## The story

You ask the librarian for "time off." The book says "vacation leave." A word search misses it. The librarian
knows they mean the same thing.

## The three steps

| Step | What you do |
|---|---|
| **1.** | Turn each card into numbers |
| **2.** | Turn the question into numbers |
| **3.** | Take the closest cards |

## New words

| Word | Plain words |
|---|---|
| **Embedding** | Numbers that hold meaning |
| **Vector database** | Storage that finds close meanings |
| **Top-k** | How many cards you take |
| **Hybrid search** | Search by word and by meaning |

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

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/word_map.py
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

## 2. Search the Cards (5 min)

You ask for "time off". The handbook says "vacation leave". A word search finds nothing. A meaning search does:

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/top3.py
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
python stage-2/lesson-2-1/demo/codes.py
```

**You should see:**

```text
  0.00  Vacation leave: 18 days
  0.00  Repair prices: BK-204 chain $25, BK-310 brake $40
  0.00  Lost and found: 60 days
```

Every card scores zero. The search is blind here.

1. Open `stage-2/lesson-2-1/demo/codes.py`. Change `USE_WORDS = False` to `USE_WORDS = True`. Save, and run it.
2. The repair card jumps to 1.00.

Put `False` back when you're done.

## Lab (11 min)

**Your job:** Build a small local search over your cards.

Copy the half-done file. It uses your `my-work/cut_cards.py` from Lesson 1.2.

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-2/lesson-2-1/practice/search.py my-work/` | `Copy-Item stage-2/lesson-2-1/practice/search.py my-work/` |

Open `my-work/search.py`, and fill the three gaps:

- [ ] **Gap 1:** embed the question, and embed the card's title with its text.
- [ ] **Gap 2:** add the two scores.
- [ ] **Gap 3:** return only the best k.

```bash
python my-work/search.py
```

**You should see:** Vacation leave at the top for "time off", and Repair prices at the top for the code.

## Checkpoint

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=2.1` | `python course.py my-check 2.1` |

**You should see:**

```text
Lesson 2.1 - Search by Meaning
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker runs 20 test questions from `data/golden.json`. The right page must be in the top 3 for at least 90% of them.

## Stuck?

| You see | Do this |
|---|---|
| `No module named 'cut_cards'` | Finish Lesson 1.2 first, or run `python course.py catch-up 2.1` and copy the file |
| `NameError: name '____' is not defined` | A gap is still there. Search the file for `____` |
| "product codes must work" | You need both scores in gap 2 |
| "Return exactly k cards" | `scored[:k]` keeps the first k. Don't type a 3 |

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

Go to **[Lesson 2.2: Answer With a Source](../../stage-2/lesson-2-2/README.md)**.

---

📚 Part of **RAG for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
