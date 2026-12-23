"""Scores the learner's own files. Each check returns 3 (passed, hint) pairs. It never shows the answer."""
import re

from lab.base import ROOT, probe, read_json, run, throwaway, why

NEXT = "ML and GPUs, MLOps or AI Agents for AI/ML Systems"
RIGHT_PAGES = {"1": 4, "2": 5, "3": 7, "4": 9, "5": 1}


def handbook_pages():
    book = (ROOT / "data/handbook.txt").read_text(encoding="utf-8")
    return {int(n): text for n, text in re.findall(r"--- page (\d+) ---\n(.*?)(?=\n--- page |\Z)", book, re.S)}


def check_pages(work):
    mine, pages = read_json(work / "pages.json"), handbook_pages()
    rows = mine if isinstance(mine, dict) and all(isinstance(r, dict) for r in mine.values()) else {}
    full = set(rows) == set(RIGHT_PAGES) and all(r.get("page") in pages for r in rows.values())
    wrong = [n for n, page in RIGHT_PAGES.items() if rows.get(n, {}).get("page") != page]
    quoted = full and all(len(str(r.get("quote", ""))) >= 5 and str(r["quote"]) in pages[r["page"]] for r in rows.values())
    return [
        (full, "pages.json needs all five questions. Each page is a number from 1 to 10, with no quotes around it."),
        (full and not wrong, f"Look again at question {', '.join(wrong)}. Search the handbook for a word from the question."),
        (quoted, "Each quote must be copied exactly from the page you picked. Don't write it in your own words."),
    ]


CUT = """
from cut_cards import cut
book = open("data/handbook.txt", encoding="utf-8").read()
new = '''--- page 1 ---
Home | Rules | Contact
# Parking
Date: 2026-05-05 | Who: managers
''' + "\\n".join(f"Line {i} has six short words." for i in range(12)) + "\\nBlue Kite Bikes - staff handbook\\n"
print(json.dumps({"cards": cut(book), "new": cut(new)}))
"""


def check_cut(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, CUT)
    cards, new = (seen["cards"], seen["new"]) if seen else ([], [])
    text = " ".join(card["text"] for card in cards)
    clean = bool(cards) and all(card["text"].strip() for card in cards) and "Home |" not in text and "Kite Bikes -" not in text
    rows = ["BK-204" in card["text"] for card in cards], ["BK-415" in card["text"] for card in cards]
    whole = any(rows[0]) and rows[0] == rows[1]
    shared = len(new) > 2 and all(a["text"].splitlines()[-1] == b["text"].splitlines()[0] for a, b in zip(new, new[1:]))
    by_page = {card["page"]: (card["date"], card["who"]) for card in cards}
    labels = len(by_page) == 10 and by_page.get(8) == ("2026-04-01", "managers") and by_page.get(3) == ("2023-02-01", "everyone")
    return [
        (clean and whole, f"No card may be empty or hold a menu or footer line. The price table stays on one card.{why(done)}"),
        (shared, f"I tried a longer page. Each new card should start with the last line of the card before it.{why(done)}"),
        (labels, f"Every card needs its page as a number, its date and who may read it.{why(done)}"),
    ]


SEARCH = """
from search import search
from cut_cards import load
cards, golden = load(), json.load(open("data/golden.json", encoding="utf-8"))
found = [[c["page"] for c in search(g["q"], cards)] for g in golden]
hits = sum(g["page"] in f for g, f in zip(golden, found)) / len(golden)
top = search("How much time off do I get?", cards, k=2)
print(json.dumps({"hits": hits, "codes": [search(f"What does {c} cost?", cards)[0]["page"] for c in ("BK-204", "BK-415")],
                  "words_only": search("unwell", cards)[0]["page"], "k": [len(top), max(map(len, found))],
                  "order": top[0]["score"] >= top[1]["score"], "off": top[0]["title"]}))
"""


def check_search(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, SEARCH)
    seen = seen or {"hits": 0, "codes": [], "k": [], "order": False, "off": "", "words_only": 0}
    return [
        (seen["off"] == "Vacation leave" and seen["words_only"] == 7,
         f"Searching by meaning should find vacation leave for 'time off', and sick days for 'unwell'.{why(done)}"),
        (seen["hits"] >= 0.9 and seen["codes"] == [5, 5],
         f"The right page is in the top 3 for {seen['hits']:.0%} of the test questions. The target is 90%, and product codes must work.{why(done)}"),
        (seen["k"] == [2, 3] and seen["order"], f"Return exactly k cards, with the best score first.{why(done)}"),
    ]


HELPER = """
from helper import answer
golden = json.load(open("data/golden.json", encoding="utf-8"))
replies = [answer(g["q"]) for g in golden[3:]]
print(json.dumps({"right": sum(g["must"] in r["answer"] and [s["page"] for s in r["sources"]] == [g["page"]] for g, r in zip(golden[3:], replies)),
  "tricks": [answer(q) for q in ("What is the wifi password?", "Do you sell boats?")],
  "staff": answer("What is the pay raise budget?"), "boss": answer("What is the pay raise budget?", user="managers")}))
"""


def check_helper(work):
    with throwaway(work) as folder:
        seen, done = probe(folder, HELPER)
    seen = seen or {"right": 0, "tricks": [{"answer": "x", "sources": [1]}], "staff": {"answer": "4 percent"}, "boss": {"answer": ""}}
    return [
        (seen["right"] >= 16, f"The answer and its page should both be right. {seen['right']} of 17 test questions are.{why(done)}"),
        (all("don't know" in r["answer"] and r["sources"] == [] for r in seen["tricks"]),
         f"Two questions aren't in the handbook. The helper should say it doesn't know, with no source.{why(done)}"),
        ("4 percent" not in seen["staff"]["answer"] and "4 percent" in seen["boss"]["answer"],
         f"The pay raise page is for managers only. Filter the cards before the search.{why(done)}"),
    ]


FRESH = """
from score_helper import freshen
cards = [{"title": "A", "date": "2025-01-01", "n": 1}, {"title": "A", "date": "2026-01-01", "n": 2},
         {"title": "A", "date": "2026-01-01", "n": 3}, {"title": "B", "date": "2020-01-01", "n": 4}]
print(json.dumps([c["n"] for c in freshen(cards)]))
"""


def check_scores(work):
    with throwaway(work) as folder:
        done = run(["my-work/score_helper.py"], folder)
        found = read_json(folder / "my-work/scores.json") or {}
        fresh, _ = probe(folder, FRESH)
    before, after = found.get("before", {}), found.get("after", {})
    return [
        (before.get("search", 0) >= 0.9 and after.get("search", 0) >= 0.9, f"The search score should be 0.9 or more.{why(done)}"),
        (0.8 <= before.get("answer", 0) < after.get("answer", 0), f"The answer score should go up once the old rule is gone.{why(done)}"),
        (fresh == [2, 3, 4], f"freshen should drop only the older cards. A title with one page always stays.{why(done)}"),
    ]


LESSONS = {
    "1.1": ("Closed Book, Open Book", "answer from the right page, and show it", ["pages.json"], check_pages),
    "1.2": ("Cut the Book Into Cards", "cut a document into labeled cards", ["cut_cards.py"], check_cut),
    "2.1": ("Search by Meaning", "find the right card by meaning and by word", ["search.py"], check_search),
    "2.2": ("Answer With a Source", "answer with a source, or say I don't know", ["helper.py"], check_helper),
    "3.1": ("Is It Really Right?", "score the search and the answer apart", ["score_helper.py"], check_scores),
}
