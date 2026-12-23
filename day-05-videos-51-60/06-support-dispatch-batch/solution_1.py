"""Support Dispatch Batch — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

# ## Problem Description

# Your support backend receives tickets and assigns only eligible, open tickets to an existing support team. The function must be reusable for multiple accepted statuses and priority thresholds.

# ## Requirements

# 1. Define `dispatch(tickets, teams, *accepted_statuses, min_priority=2)` and return the assigned ticket report plus a skipped count.
# 2. Ignore a ticket if its status is not accepted, priority is below the threshold, or its team does not exist.
# 3. For each assigned ticket use the **first agent** in the team's tuple (teams are guaranteed nonempty).
# 4. Use `continue` meaningfully for excluded tickets.
# 5. Call `dispatch(tickets, teams, "open", min_priority=2)` and print IDs in original order.
# 6. Count the assigned and skipped records; the original inputs must stay unchanged.

# ## Expected Output for the Provided Input

# ```text
# T-102 -> omar
# T-104 -> omar
# T-106 -> sara
# Assigned: 3
# Skipped: 3
# ```


teams = {
    "auth": ("mona",),
    "billing": ("omar", "ali"),
    "infra": ("sara",)
}
tickets = [
    {"id": "T-101", "priority": 1, "team": "auth", "status": "open"},
    {"id": "T-102", "priority": 3, "team": "billing", "status": "open"},
    {"id": "T-103", "priority": 2, "team": "auth", "status": "closed"},
    {"id": "T-104", "priority": 2, "team": "billing", "status": "open"},
    {"id": "T-105", "priority": 1, "team": "infra", "status": "open"},
    {"id": "T-106", "priority": 3, "team": "infra", "status": "open"},
]

# TODO: Define dispatch(tickets, teams, *accepted_statuses, min_priority=2).
# TODO: Return computed assigned entries and skipped count.
# TODO: Call, then print the report.
#sol:

def dispatch(tickets,teams, *accepted_statuses, min_priority=2):
    assigned,skipped=0,0
    report={}
    for ticket in tickets:
        if ticket["priority"] >= min_priority and ticket["team"] in teams and ticket["status"] in accepted_statuses:
            assigned+=1
            report[ticket["id"]]=teams[ticket["team"]][0]
            pass
        else:
            skipped+=1
            continue
    return report,assigned,skipped
reports,*counts=dispatch(tickets,teams, "open", min_priority=2)
for report in reports:
    print(f"{report} -> {reports[report]} ")
print(f"""assigned: {counts[0]}
skipped: {counts[1]}""")
# ## Requirements

# 1. Define `dispatch(tickets, teams, *accepted_statuses, min_priority=2)` and return the assigned ticket report plus a skipped count.
# 2. Ignore a ticket if its status is not accepted, priority is below the threshold, or its team does not exist.
# 3. For each assigned ticket use the **first agent** in the team's tuple (teams are guaranteed nonempty).
# 4. Use `continue` meaningfully for excluded tickets.
# 5. Call `dispatch(tickets, teams, "open", min_priority=2)` and print IDs in original order.
# 6. Count the assigned and skipped records; the original inputs must stay unchanged.

# ## Expected Output for the Provided Input

# ```text
# T-102 -> omar
# T-104 -> omar
# T-106 -> sara
# Assigned: 3
# Skipped: 3
# ```

