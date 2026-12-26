"""Two vacation rules sit in the index. Change KEEP_OLD to False, and run it again."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.reader import read

KEEP_OLD = True
CARDS = [{"date": "2026-02-01", "text": "Full-time team members now receive 18 days of vacation leave, starting this January."},
         {"date": "2023-02-01", "text": "Staff get 12 days of vacation leave each year."}]

cards = CARDS if KEEP_OLD else CARDS[:1]
line, card = read("How many days of vacation leave do staff get each year?", cards)
print(f"{line} ({card['date']})")
