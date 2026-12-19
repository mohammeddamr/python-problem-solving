"""Predict the Output — While, Aliases & Conditions | Day 04.
Write predictions in README.md BEFORE executing this file.
"""

state = {"routes": ["/pay", "/status"], "enabled": True}
shadow = state.copy() #shallow copy 
alias = state #same ref 

requests = ["/pay", "/legacy", "/pay", "/status"]
index = 0
allowed_count = 0

while index < len(requests): #4 itirations
    route = requests[index] #

    if route in shadow["routes"] and alias["enabled"]:
        allowed_count += 1 # pay pay status = 3
    elif route == "/legacy":
        shadow["routes"].append("/legacy") # once

    index += 1
else:
    print("FINISHED", index) #finshed 4 

#state=alias={"routes": ["/pay", "/status","/legacy"], "enabled": True}
#shadow={"routes": ["/pay", "/status","/legacy"], "enabled": True}

print(allowed_count)#3
print(state["routes"])#["/pay", "/status","/legacy"]
print(shadow["routes"] is state["routes"]) #True

alias["enabled"] = False #state=alias={"routes": ["/pay", "/status","/legacy"], "enabled": False}
print(shadow["enabled"]) #True
print(state["enabled"]) #False
print("legacy" in shadow["routes"]) #False dueto the /
print("ready" if allowed_count >= 3 else "blocked") #ready
print((0 or "online") and not 0) #True
