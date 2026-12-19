"""Predict the Output — For Loops & Argument Packing — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

# Predict the output in README.md before running this script.

records = [2, 4, 7, 8]
copy_records = records.copy()

for value in records:
    if value % 2:
        break
else:
    print("ALL EVEN")

print(value)
copy_records.append(10)
print(records)
print(copy_records[-2:])

def summarize(name, *numbers, active=True, **labels):
    total = 0
    for number in numbers:
        total += number
    return name, total, active, labels.get("region", "global")

settings = {"region": "me"}
result = summarize("api", *records[:2], **settings)
print(result)
print(summarize("db", 5, active=False)[-1])
print(len(settings))
