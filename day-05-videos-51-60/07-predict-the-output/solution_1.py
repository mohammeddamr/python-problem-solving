"""Predict the Output — For Loops & Argument Packing — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

# Predict the output in README.md before running this script.

records = [2, 4, 7, 8]
copy_records = records.copy() #copy_records=[2, 4, 7, 8] w law wahed atghaiar msh hiqasar fy el tanyshallow copy

for value in records: #law feh ay odd number gwa hi3ml break w mi3mlsh el else 
    if value % 2:
        break
else:
    print("ALL EVEN")

print(value) #7 Because the for and if donot make a separted scope in python
copy_records.append(10) #copy_records=[10,2, 4, 7, 8]
print(records) #records = [2, 4, 7, 8]
print(copy_records[-2:]) # [7,8]

def summarize(name, *numbers, active=True, **labels): ## labels hena bettgm3 fy dict 
    total = 0
    for number in numbers:
        total += number # sum(numbers)
    return name, total, active, labels.get("region", "global")
#nochange,sum(numbers),active and default=True,higeb el region w law mad mawgowda hirgha b global 
settings = {"region": "me"}
result = summarize("api", *records[:2], **settings) #name=api,2+4=6,true,"me"
print(result)#name=api,2+4=6,true,"me"
print(summarize("db", 5, active=False)[-1])#global
print(len(settings))#1
