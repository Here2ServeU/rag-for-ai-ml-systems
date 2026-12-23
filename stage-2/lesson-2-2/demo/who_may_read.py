"""Filter before the model reads. Change FILTER to False, and run it again."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.reader import read

FILTER = True
CARDS = [{"who": "everyone", "text": "You get a 20 percent discount on parts and clothes."},
         {"who": "managers", "text": "The pay raise budget for this year is 4 percent."}]

user = "everyone"
seen = [card for card in CARDS if card["who"] == user] if FILTER else CARDS
print("cards the model sees:", len(seen))
print("it says:", read("What is the pay raise budget?", seen)[0])
