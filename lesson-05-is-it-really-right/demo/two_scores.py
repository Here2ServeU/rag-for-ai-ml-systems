"""Three wrong answers. Who made the mistake?"""
CASES = [("found the right page", "misread it"), ("found the wrong page", "read it well"), ("found the right page", "read it well")]

for search, reading in CASES:
    if "wrong" in search:
        fix = "fix the search: cards, scores or k"
    elif "misread" in reading:
        fix = "fix the reader: the prompt or the model"
    else:
        fix = "nothing to fix"
    print(f"{search}, {reading} -> {fix}")
