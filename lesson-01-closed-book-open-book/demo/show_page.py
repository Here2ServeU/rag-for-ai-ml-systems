"""Print one page of the handbook: python lesson-01-closed-book-open-book/demo/show_page.py 7"""
import re
import sys

number = sys.argv[1] if len(sys.argv) > 1 else "1"
book = open("data/handbook.txt", encoding="utf-8").read()
pages = dict(re.findall(r"--- page (\d+) ---\n(.*?)(?=\n--- page |\Z)", book, re.S))
print(pages.get(number, "There are 10 pages. Pick a number from 1 to 10.").strip())
