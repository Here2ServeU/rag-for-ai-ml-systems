"""What the model really gets: the rules, the cards, then the question."""
RULES = """Answer only from the cards below.
Name the page for each claim.
If the cards don't say, answer: I don't know."""
CARDS = ["[page 4] A customer can return a bike within 30 days and get a full refund."]
QUESTION = "How long does a customer have to return a bike?"

print("\n\n".join([RULES, "\n".join(CARDS), f"Question: {QUESTION}"]))
