"""Production Incident Monitor | Day 04 | Videos 41–50.
Independent solution: see README.md. No finished solution included.
"""

# ## Requirements

# 1. Process `events` sequentially with a `while` loop, keeping their order.
# 2. For each event, classify it using this priority:
#    - Service not found in `services` → count one **unknown event**, do nothing else.
#    - Service exists but `enabled` is `False` → count one **disabled event**, do nothing else.
#    - Status is in `fail_statuses` → increment that service's `failure_count` and increment **counted failures**.
#    - Otherwise → count one **healthy event**, with no counter change.
# 3. If an enabled service reaches or exceeds its `threshold` after a counted failure and has not previously triggered an alert, print `ALERT: service at event N` and add that service to an alert set.
# 4. A service should trigger **at most one** alert even if further failure events arrive. Do not reset failure counts.
# 5. Don't mutate the original `events` list or its tuples. You may update the service counters in `services`.
# 6. Print: processed events, counted failures, disabled events, unknown events, healthy events, number of alerts, and alphabetically sorted alert service names.
# 7. Print final failure counts for `auth`, `payments`, `search` from the updated dictionary.
# 8. Ensure the five event categories (counted failures, disabled, unknown, healthy) add up to total processed events.

# ## Expected Output

# ```text
# ALERT: payments at event 5
# ALERT: auth at event 7

# Processed: 10
# Counted Failures: 6
# Disabled Events: 2
# Unknown Events: 1
# Healthy Events: 1
# Alerts Raised: 2
# Alert Services: ['auth', 'payments']
# Final Failures: auth=4, payments=3, search=0
# ```


services = {
    "auth": {"failure_count": 1, "threshold": 3, "enabled": True},
    "payments": {"failure_count": 0, "threshold": 2, "enabled": True},
    "search": {"failure_count": 0, "threshold": 2, "enabled": False}
}
events = [
    ("auth", "error"),
    ("payments", "timeout"),
    ("search", "error"),
    ("auth", "ok"),
    ("payments", "error"),
    ("payments", "error"),
    ("auth", "timeout"),
    ("ghost", "error"),
    ("auth", "error"),
    ("search", "ok")
]
fail_statuses = {"error", "timeout"}
# TODO: Initialize counters and an alert set.
# TODO: Process events with a while loop and ordered conditions.
# TODO: Raise each incident alert only once.
# TODO: Print the event accounting and final service report.

i,cf,de,he,ue,ar=0,0,0,0,0,0
alert=[]
while i < len(events):
    s=events[i]
    if s[0] in services:
        if services[s[0]]["enabled"]:
            if s[1] in fail_statuses:
                cf+=1
                services[s[0]]["failure_count"]+=1
                if services[s[0]]["failure_count"] == services[s[0]]["threshold"]:
                    print(f"ALERT:{s[0]} at event {i+1}")
                    ar+=1
                    alert.append(s[0])
            else:
                he+=1
        else:
            de+=1
    else:
        ue+=1

    i+=1

print(f""" 
# Processed: {i} or {cf+de+ue+he}
# Counted Failures: {cf}
# Disabled Events: {de}
# Unknown Events: {ue}
# Healthy Events: {he}
# Alerts Raised: {ar}
# Alert Services: {sorted(alert)}
# Final Failures: auth={services["auth"]["failure_count"]}, payments={services["payments"]["failure_count"]}, search={services["search"]["failure_count"]}
# ```

""")
# ## Requirements

# 1. Process `events` sequentially with a `while` loop, keeping their order.
# 2. For each event, classify it using this priority:
#    - Service not found in `services` → count one **unknown event**, do nothing else.
#    - Service exists but `enabled` is `False` → count one **disabled event**, do nothing else.
#    - Status is in `fail_statuses` → increment that service's `failure_count` and increment **counted failures**.
#    - Otherwise → count one **healthy event**, with no counter change.
# 3. If an enabled service reaches or exceeds its `threshold` after a counted failure and has not previously triggered an alert, print `ALERT: service at event N` and add that service to an alert set.
# 4. A service should trigger **at most one** alert even if further failure events arrive. Do not reset failure counts.
# 5. Don't mutate the original `events` list or its tuples. You may update the service counters in `services`.
# 6. Print: processed events, counted failures, disabled events, unknown events, healthy events, number of alerts, and alphabetically sorted alert service names.
# 7. Print final failure counts for `auth`, `payments`, `search` from the updated dictionary.
# 8. Ensure the five event categories (counted failures, disabled, unknown, healthy) add up to total processed events.

