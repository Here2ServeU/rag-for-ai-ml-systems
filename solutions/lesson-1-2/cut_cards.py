"""Turn the handbook into small cards. Every card keeps a label that says where it came from."""
import json
import re

JUNK = ("Home |", "Blue Kite Bikes -")


def cut(book, size=30):
    """Return a list of cards. Each card holds about `size` words, and shares one line with the card before it."""
    cards = []
    for number, page in re.findall(r"--- page (\d+) ---\n(.*?)(?=\n--- page |\Z)", book, re.S):
        # Gap 1: keep a line only if it isn't blank and doesn't start with the junk. startswith(JUNK) checks both kinds.
        lines = [line.strip() for line in page.splitlines() if line.strip() and not line.startswith(JUNK)]
        title = lines[0].lstrip("# ")
        date, who = re.match(r"Date: (\S+) \| Who: (\w+)", lines[1]).groups()
        rows = [line for line in lines[2:] if line.startswith("|")]
        pieces = ["\n".join(rows)] if rows else []  # a table stays whole
        pieces += [line for line in lines[2:] if not line.startswith("|")]

        groups, now = [], []
        for piece in pieces:
            if now and len(" ".join(now + [piece]).split()) > size:
                groups.append(now)
                # Gap 2: start the next card with the last line of this one, so an idea isn't cut in two.
                now = [now[-1]]
            now.append(piece)
        groups.append(now)

        for i, group in enumerate(groups, 1):
            # Gap 3: label the card with its page number, its date and who may read it.
            cards.append({"id": f"p{number}-{i}", "title": title, "page": int(number), "date": date, "who": who,
                          "text": "\n".join(group)})
    return cards


def load():
    with open("data/handbook.txt", encoding="utf-8") as file:
        return cut(file.read())


if __name__ == "__main__":
    cards = load()
    with open("my-work/cards.json", "w", encoding="utf-8") as file:
        json.dump(cards, file, indent=2)
    print(f"{len(cards)} cards")
    for card in cards[:3]:
        print(card["id"], "|", card["title"], "|", card["date"], "|", card["who"])
