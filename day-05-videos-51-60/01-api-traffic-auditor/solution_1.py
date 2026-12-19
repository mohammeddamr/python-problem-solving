"""API Traffic Auditor — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

supported_services = ["auth", "payments", "search"]
events = [
    {"service": "auth", "status": 200, "ip": "10.0.0.1"},
    {"service": "payments", "status": 503, "ip": "10.0.0.2"},
    {"service": "auth", "status": 401, "ip": "10.0.0.3"},
    {"service": "search", "status": 200, "ip": "10.0.0.2"},
    {"service": "payments", "status": 200, "ip": "10.0.0.4"},
    {"service": "auth", "status": 429, "ip": "10.0.0.3"},
    {"service": "search", "status": 503, "ip": "10.0.0.5"},
    {"service": "payments", "status": 503, "ip": "10.0.0.2"},
    {"service": "legacy", "status": 503, "ip": "10.0.0.9"},
]

# TODO: Define analyze_traffic(events, supported_services).
# TODO: Compute a reusable result using nested loops and for...else.
# TODO: Print a dynamic summary; do not hardcode the expected output.
