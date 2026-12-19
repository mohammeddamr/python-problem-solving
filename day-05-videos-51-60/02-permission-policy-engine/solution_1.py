"""Permission Policy Engine — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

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

# TODO: Define authorize(role, *actions) returning (decision, reason).
# TODO: Iterate over requests; call using *unpacking.
# TODO: Print the report and totals.
