"""Scoped Access Audit — Day 06 | Independent solution
Videos: 61–70 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

users = {
    "mona": {"active": True, "routes": {"/pay", "/refund"}},
    "omar": {"active": False, "routes": {"/pay"}},
    "sara": {"active": True, "routes": {"/status"}}
}
checks = [
    ("mona", ("/pay", "/refund"), {"require_active": True}),
    ("omar", ("/pay",), {"require_active": True}),
    ("sara", ("/status",), {}),
    ("mona", ("/pay", "/admin"), {"require_active": False}),
]
audit_checks = 0

# TODO: Define check_access(username, *requested_routes, **flags).
# TODO: Increment global audit_checks once per call.
# TODO: Print dynamic decisions and the final counter.
