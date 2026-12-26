"""A source is a promise. Check that the page really says it."""
PAGES = {4: "A customer can return a bike within 30 days and get a full refund."}
CLAIMS = [("within 30 days", 4), ("within 90 days", 4)]

for words, page in CLAIMS:
    print(f"'{words}' on page {page}? {'yes' if words in PAGES[page] else 'NO, check this answer'}")
