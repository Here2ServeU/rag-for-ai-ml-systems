"""Ten words, and where they sit on the map."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.embed import DIRECTIONS, embed

WORDS = ["vacation", "holiday", "leave", "sick", "doctor", "refund", "receipt", "brake", "chain", "helmet"]

groups = {}
for word in WORDS:
    numbers = embed(word)
    groups.setdefault(list(DIRECTIONS)[numbers.index(max(numbers))], []).append(word)
for place, words in groups.items():
    print(f"{place:11} {', '.join(words)}")
