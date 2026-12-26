"""Ask one question, with or without a page. Change GIVE_PAGE to True, and run it again."""
import sys; sys.path.insert(0, ".")  # find the lab folder

from lab.reader import guess, read

GIVE_PAGE = False
QUESTION = "How many days of vacation leave do we get?"
PAGE = {"page": 2, "text": "Full-time team members now receive 18 days of vacation leave, starting this January."}

if GIVE_PAGE:
    answer, source = read(QUESTION, [PAGE])
    print(f"{answer} (page {source['page']})")
else:
    print(guess(QUESTION))
