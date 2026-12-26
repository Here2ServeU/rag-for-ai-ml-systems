"""Score the search and the answer apart. Then change one thing, and score again."""
import json
import sys; sys.path.insert(0, ".")  # find the lab folder

from cut_cards import load
from helper import answer
from search import search

golden = json.load(open("data/golden.json", encoding="utf-8"))


def score(cards, k=3):
    # Gap 1: the search is right when the golden page is one of the pages it found.
    hits = sum(case["page"] in [card["page"] for card in search(case["q"], cards, k)] for case in golden)
    # Gap 2: the answer is right when it holds the words it must include.
    right = sum(case["must"] in answer(case["q"], cards=cards)["answer"] for case in golden)
    return {"search": round(hits / len(golden), 2), "answer": round(right / len(golden), 2)}


def freshen(cards):
    """When two pages share a title, keep only the newest one."""
    newest = {}
    for card in cards:
        newest[card["title"]] = max(newest.get(card["title"], ""), card["date"])
    # Gap 3: keep a card only if its date is the newest one for its title.
    return [card for card in cards if card["date"] == newest[card["title"]]]


if __name__ == "__main__":
    cards = load()
    before, after = score(cards), score(freshen(cards))
    improved = [name for name in before if after[name] > before[name]]
    with open("my-work/scores.json", "w", encoding="utf-8") as file:
        json.dump({"before": before, "after": after, "improved": improved}, file, indent=2)
    print("before:", before)
    print("after: ", after)
    print("improved:", ", ".join(improved) or "nothing")
