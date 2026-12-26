"""The question says "time off". No page does."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.embed import closeness, embed

CARDS = ["Vacation leave: 18 days", "Sick days: call before 8:00", "Returns: 30 days with a receipt", "Lost and found: 60 days"]
question = "How much time off do I get?"

print("cards with the words 'time off':", sum("time off" in card for card in CARDS))
scores = sorted(((closeness(embed(question), embed(card)), card) for card in CARDS), reverse=True)
for score, card in scores[:3]:
    print(f"  {score:.2f}  {card}")
