"""Support Dispatch Batch — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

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
