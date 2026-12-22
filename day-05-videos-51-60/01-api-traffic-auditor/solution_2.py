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
    count={}
    failed_ips=set()
    ignored,processsed,failed=0,0,0
    for service in supported_services:
        count[service] = {"req":0 , "failed":0}
    for event in events:
        if event["service"] in count:
            processsed+=1
            count[event["service"]]["req"]+=1
            if event["status"] >= 400:
                failed+=1
                count[event["service"]]["failed"]+=1
                failed_ips.add(event["ip"])
        else:
            ignored+=1
    return count,ignored,failed,processsed,list(failed_ips)

count,ignored,failed,processsed,ips=analyze_traffic(events,supported_services)

for service in count:
    print(f"""{service} | requests={count[service]["req"]} | failed={count[service]["failed"]}""")

print(f"""processed: {processsed}
failed:{failed}
ignored: {ignored}
ips:{ips}
""")

