"""Common mistakes, and the score each one should get: (lesson, file, old text, new text, points)."""
WRONG = [
    ("1.1", "pages.json", '"page": 4', '"page": 3', [True, False, False]),
    ("1.1", "pages.json", "for 60 days", "about two months", [True, True, False]),
    ("1.2", "cut_cards.py", "not line.startswith(JUNK)]", 'not line.startswith("Home |")]', [False, True, True]),
    ("1.2", "cut_cards.py", "now = [now[-1]]", "now = []", [True, False, True]),
    ("1.2", "cut_cards.py", "int(number)", "number", [True, True, False]),
    ("2.1", "search.py", "meaning_score(question, card) + word_score(question, card)", "word_score(question, card)", [False, True, True]),
    ("2.1", "search.py", "scored[:k]", "scored[:3]", [True, True, False]),
    ("2.2", "helper.py", 'user == "managers" or card["who"] == "everyone"', "True", [True, True, False]),
    ("2.2", "helper.py", 'card["score"] >= BAR', "True", [True, False, True]),
    ("3.1", "score_helper.py", 'card["date"] == newest[card["title"]]', "True", [True, False, False]),
    ("3.1", "score_helper.py", 'card["date"] == newest[card["title"]]', 'card["date"] >= "2026"', [True, True, False]),
]
