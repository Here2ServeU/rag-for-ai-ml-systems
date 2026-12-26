"""The full helper: question, search, answer and source. It uses your cut_cards.py and search.py."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from cut_cards import load
from lab.reader import read
from search import search

BAR = 0.6  # below this score, the card probably isn't about the question
DONT_KNOW = "I don't know. It isn't in the handbook."


def answer(question, user="everyone", cards=None):
    """user is "everyone" or "managers". Managers may read every card."""
    cards = load() if cards is None else cards
    # Gap 1: keep the cards this user may read. Everyone reads "everyone" cards. Managers read all of them.
    allowed = [card for card in cards if user == "managers" or card["who"] == "everyone"]
    # Gap 2: keep only the cards whose score reaches the bar.
    found = [card for card in search(question, allowed) if card["score"] >= BAR]
    if not found:
        return {"answer": DONT_KNOW, "sources": []}
    line, card = read(question, found)
    # Gap 3: which page did the line come from?
    return {"answer": line, "sources": [{"title": card["title"], "page": card["page"]}]}


if __name__ == "__main__":
    for question in ("How long does a customer have to return a bike?", "What does BK-310 cost?",
                     "What is the wifi password?", "What is the pay raise budget?"):
        reply = answer(question)
        pages = ", ".join(f"page {source['page']}" for source in reply["sources"]) or "no source"
        print(f"{question}\n  {reply['answer']} ({pages})")
