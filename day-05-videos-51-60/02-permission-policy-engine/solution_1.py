"""Permission Policy Engine — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""


## Requirements

# 1. Define `authorize(role, *actions)` that returns both a decision and the **first denied action**, if one exists.
# 2. If `role` is not in the policy dictionary, the reason is `unknown_role`.
# 3. If any requested action is not in the role's allowed set, deny immediately, reporting that action.
# 4. If every action passes, approve. Use a meaningful `for...else` to implement the all-passed case.
# 5. Use argument unpacking when calling the function with each user's `requested` list.
# 6. Print one result per user and compute approved/denied totals.
# 7. Do not mutate roles, requests, or permissions.

# ## Expected Output for the Provided Input

# ```text
# mona: APPROVED
# omar: DENIED deploy
# sara: APPROVED
# guest: DENIED unknown_role
# ali: APPROVED
# Approved: 3
# Denied: 2
# ```


role_permissions = {
    "viewer": {"read"},
    "editor": {"read", "write"},
    "admin": {"read", "write", "deploy"}
}
requests = [
    {"name": "mona", "role": "admin", "requested": ["read", "deploy"]},
    {"name": "omar", "role": "editor", "requested": ["read", "deploy"]},
    {"name": "sara", "role": "viewer", "requested": ["read"]},
    {"name": "guest", "role": "missing", "requested": ["read"]},
    {"name": "ali", "role": "editor", "requested": ["write", "read"]},
]

def authorize(role_permissions,requets):
    app,denied=0,0
    logs={}
    for request in requests:
        if request["role"] in role_permissions:
            role=request["role"]
            permissions=role_permissions[role]
            actions=request["requested"]
            for action in actions:
                if action not in permissions:
                    denied+=1
                    logs[request["name"]]=f"Denied ,reason: {action}"
                    break
            else:
                app+=1
                logs[request["name"]]=f"Acceptd"
        else:
            denied+=1
            logs[request["name"]]="Denied ,reason: unknown rule"
    return logs,denied,app


logs,*count=authorize(role_permissions,requests)
for log in logs:
   print(f"""{log} : {logs[log]} """)
print(f"""Approved:{count[1]} 
Denied:{count[0]}""")
## Requirements

# 1. Define `authorize(role, *actions)` that returns both a decision and the **first denied action**, if one exists.
# 2. If `role` is not in the policy dictionary, the reason is `unknown_role`.
# 3. If any requested action is not in the role's allowed set, deny immediately, reporting that action.
# 4. If every action passes, approve. Use a meaningful `for...else` to implement the all-passed case.
# 5. Use argument unpacking when calling the function with each user's `requested` list.
# 6. Print one result per user and compute approved/denied totals.
# 7. Do not mutate roles, requests, or permissions.


# TODO: Define authorize(role, *actions) returning (decision, reason).
# TODO: Iterate over requests; call using *unpacking.
# TODO: Print the report and totals.
