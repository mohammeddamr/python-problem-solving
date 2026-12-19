"""Service Config Factory — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

defaults = {"timeout": 30, "retries": 2, "region": "eu"}
profiles = [
    {"name": "payments", "options": {"timeout": 45, "region": "me"}},
    {"name": "search", "options": {"retries": 0}},
    {"name": "auth", "options": {"timeout": 10, "retries": 3, "region": "us"}},
]

# TODO: Define build_config(name, **options) with a new result each call.
# TODO: Use dictionary unpacking for each profile call.
# TODO: Print report; do not edit `defaults`.
