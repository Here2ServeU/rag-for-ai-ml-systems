"""A pretend model that reads cards. It picks the one line that fits the question best. It's free and offline."""
import re

SKIP = set("a an the is are do does i we you to of on in at it for and or my your what when where how many much long can must "
           "need get they that has have with cost costs".split())


def words(text):
    return {w for w in re.findall(r"[a-z0-9$:%-]+", text.lower()) if w not in SKIP}


def guess(question):
    """No book: it still sounds sure. That's a hallucination."""
    return "Staff get 25 days of vacation leave each year."


def read(question, cards):
    """Return (the best line, the card it came from)."""
    best, source, top = "", None, -1.0
    for card in cards:
        for line in re.split(r"(?<=[.!?])\s+|\n", card["text"]):
            score = len(words(question) & words(line))
            if score > top:
                best, source, top = line, card, score
    return best, source
