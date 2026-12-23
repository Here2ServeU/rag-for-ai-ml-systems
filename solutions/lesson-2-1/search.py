"""Find the right cards by meaning, and by exact words. It uses your cut_cards.py from Lesson 1.2."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from cut_cards import load
from lab.embed import closeness, embed
from lab.reader import words


def meaning_score(question, card):
    # Gap 1: how close is the question to the card's title and text? Embed both.
    return closeness(embed(question), embed(card["title"] + " " + card["text"]))


def word_score(question, card):
    """The share of the question's words that are really on the card."""
    asked = words(question)
    return len(asked & words(card["title"] + " " + card["text"])) / len(asked) if asked else 0.0


def search(question, cards, k=3):
    """Return the k best cards, best first. Each one gets a score."""
    # Gap 2: add the two scores together.
    scored = [dict(card, score=round(meaning_score(question, card) + word_score(question, card), 3)) for card in cards]
    scored.sort(key=lambda card: card["score"], reverse=True)
    # Gap 3: keep only the first k.
    return scored[:k]


if __name__ == "__main__":
    cards = load()
    for question in ("How much time off do I get?", "What does BK-310 cost?"):
        print(question)
        for card in search(question, cards):
            print(f"  {card['score']:.2f}  page {card['page']}  {card['title']}")
