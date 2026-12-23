"""Search for a product code. Change USE_WORDS to True, and run it again."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.embed import closeness, embed

USE_WORDS = False
CARDS = ["Vacation leave: 18 days", "Repair prices: BK-204 chain $25, BK-310 brake $40", "Lost and found: 60 days"]
question = "What does BK-310 cost?"

for card in CARDS:
    score = closeness(embed(question), embed(card))
    if USE_WORDS:
        score += "BK-310" in card
    print(f"  {score:.2f}  {card}")
