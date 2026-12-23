"""Cut a table in half, and ask for a price. Change KEEP_WHOLE to True, and run it again."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.reader import read

KEEP_WHOLE = False
TABLE = ["| Code | Repair | Price |", "| BK-204 | New chain | $25 |", "| BK-310 | Brake fix | $40 |", "| BK-415 | Flat tire | $15 |"]

if KEEP_WHOLE:
    cards = [{"text": "\n".join(TABLE)}]
else:
    cards = [{"text": "\n".join(TABLE[:2])}]  # the second half landed on another card, and the search missed it
line, _ = read("What is the price of repair BK-310?", cards)
print("the reader picked:", line)
