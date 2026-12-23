"""Cut the same page three ways."""
PAGE = """Ask your manager two weeks before you go. You can carry 5 unused days into the next year. Leave in December fills up first, so ask early."""

words = PAGE.split()
for size in (3, 12, 100):
    cards = [" ".join(words[i:i + size]) for i in range(0, len(words), size)]
    print(f"size {size}: {len(cards)} cards. The first one: {cards[0]!r}")
