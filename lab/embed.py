"""A tiny practice embedding. Real models learn meaning from huge amounts of text. We typed ours in by hand.

Each line below is one direction on the map. A text gets one number for each direction.
"""
import math
import re

DIRECTIONS = {
    "time off": "vacation leave holiday holidays trip",
    "illness": "sick ill unwell doctor fever",
    "money back": "return returns returned refund receipt credit",
    "shop hours": "open opening close hours shut sunday monday",
    "fixing": "repair repairs fix chain brake tire broken flat",
    "riding": "ride rides helmet test wear",
    "wages": "pay raise raises salary budget wages",
    "lost things": "lost missing found items box",
    "saving money": "discount cheaper parts clothes",
}
WORDS = {word: i for i, words in enumerate(DIRECTIONS.values()) for word in words.split()}


def embed(text):
    """Turn text into a list of numbers, one for each direction."""
    text = text.lower().replace("time off", "vacation")
    numbers = [0.0] * len(DIRECTIONS)
    for word in re.findall(r"[a-z]+", text):
        if word in WORDS:
            numbers[WORDS[word]] += 1
    return numbers


def closeness(a, b):
    """1.0 means the two texts point the same way. 0.0 means they have nothing in common."""
    length = math.hypot(*a) * math.hypot(*b)
    return sum(x * y for x, y in zip(a, b)) / length if length else 0.0
