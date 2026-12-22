"""API Traffic Auditor — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""


# ## Requirements

# 1. Define `analyze_traffic(events, supported_services)` that **returns** the summary data; printing must happen outside the function.
# 2. For each recognized service, count **all** its requests and those with status `>= 400`.
# 3. Track unique IP addresses that generated failed requests in recognized services.
# 4. Count events with an unsupported service separately as `Ignored`.
# 5. Use a nested loop and a meaningful `for...else` (the `else` should run only when no supported service matched). Use `break` when the matching service is found.
# 6. Display supported service results in the order listed in `supported_services`, then totals and sorted failed IPs.
# 7. Keep the original `events` and `supported_services` unchanged.

# ## Expected Output for the Provided Input

# ```text
# auth | requests=3 | failed=2
# payments | requests=3 | failed=2
# search | requests=2 | failed=1
# Processed: 8
# Failed: 5
# Ignored: 1
# Failed IPs: ['10.0.0.2', '10.0.0.3', '10.0.0.5']
# ```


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


def analyze_traffic(events,supported_services) :
    ignored,processed,failed=0,0,0
    ip=set()
    counter={}
    for service in supported_services:
        counter[service]={"req":0,"failed":0}
    for event in events:
        for service in supported_services:
            if event["service"]==service:
                processed+=1
                counter[service]["req"]+=1
                if event["status"] >=400:
                    failed+=1
                    counter[service]["failed"]+=1
                    ip.add(event["ip"])
                break
        else:
            ignored+=1
    return counter,ip,ignored,processed,failed

counter,ip,*numbers=analyze_traffic(events,supported_services)

for s in counter:
    print(f"""{s} | requests:{counter[s]["req"]} | failed:{counter[s]["failed"]} """)
print(f"""processed:{numbers[1]}
failed:{numbers[2]}
ignored:{numbers[0]} """)

# 5. Use a nested loop and a meaningful `for...else` (the `else` should run only when no supported service matched). Use `break` when the matching service is found.
