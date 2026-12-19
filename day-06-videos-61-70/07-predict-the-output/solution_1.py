"""Predict the Output — File Cursor, Recursion & Built-ins — Day 06 | Independent solution
Videos: 61–70 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

# Predict the output in README.md before running this script.

f = open("cursor.txt", "r")
first = f.read(2)
position = f.tell()
f.seek(0)
line = f.readline().strip()
piece = f.read(2)
f.close()

def compress(text):
    if len(text) <= 1:
        return text
    if text[0] == text[1]:
        return compress(text[1:])
    return text[0] + compress(text[1:])

normalize = lambda value: value.strip().lower()

print(first, position)
print(line)
print(piece)
print(compress("aaabbcc"))
print(normalize(" API "))
print(all([True, 1, "x"]))
print(any([0, "", 5]))
print(sum([3, 4], 10))
