"""Remove the lines that repeat on every page."""
from collections import Counter

lines = [line.strip() for line in open("data/handbook.txt", encoding="utf-8")]
counts = Counter(line for line in lines if line)
junk = [line for line, count in counts.items() if count == 10]
kept = [line for line in lines if line and line not in junk]
print(f"{len(lines)} lines before, {len(kept)} after")
print("removed:", junk)
